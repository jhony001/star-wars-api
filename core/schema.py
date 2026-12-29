import strawberry
from graphql import GraphQLError
from typing import List, Optional

from core.models import Character, Movie, Planet


DEFAULT_PAGE_SIZE = 100
MAX_PAGE_SIZE = 100


def paginate(queryset, limit: int, offset: int):
    """Bound public list queries and make pagination deterministic."""
    if not 1 <= limit <= MAX_PAGE_SIZE or offset < 0:
        raise GraphQLError(f"limit must be between 1 and {MAX_PAGE_SIZE}; offset must be non-negative")
    return queryset.order_by("pk")[offset:offset + limit]


@strawberry.type
class PlanetType:
    id: int
    name: str
    climate: str
    terrain: str

    @staticmethod
    def from_model(obj: Planet) -> "PlanetType":
        return PlanetType(
            id=obj.id,
            name=obj.name,
            climate=obj.climate,
            terrain=obj.terrain,
        )


@strawberry.type
class MovieType:
    id: int
    title: str
    opening_crawl: str
    director: str
    producers: str
    release_date: str

    @staticmethod
    def from_model(obj: Movie) -> "MovieType":
        return MovieType(
            id=obj.id,
            title=obj.title,
            opening_crawl=obj.opening_crawl,
            director=obj.director,
            producers=obj.producers,
            release_date=(obj.release_date.isoformat() if getattr(obj, 'release_date', None) is not None else ''),
        )


@strawberry.type
class CharacterType:
    id: int
    name: str
    height: str
    mass: str
    gender: str
    movies: List[MovieType]
    homeworld: Optional[PlanetType]

    @staticmethod
    def from_model(obj: Character) -> "CharacterType":
        return CharacterType(
            id=obj.id,
            name=obj.name,
            height=obj.height,
            mass=obj.mass,
            gender=obj.gender,
            movies=[MovieType.from_model(m) for m in obj.movies.all()],
            homeworld=(
                PlanetType.from_model(obj.homeworld)
                if obj.homeworld else None
            )
        )


@strawberry.type
class Query:
    def resolve_characters(
        self, name: Optional[str] = None, limit: int = DEFAULT_PAGE_SIZE, offset: int = 0
    ) -> List[CharacterType]:
        """Return characters, optionally filtering by `name` (case-insensitive contains)."""
        qs = Character.objects.select_related("homeworld").prefetch_related("movies")
        if name:
            qs = qs.filter(name__icontains=name)
        return [CharacterType.from_model(c) for c in paginate(qs, limit, offset)]

    characters: List[CharacterType] = strawberry.field(resolver=resolve_characters)

    def resolve_character(self, id: int) -> Optional[CharacterType]:
        try:
            c = Character.objects.select_related("homeworld").prefetch_related("movies").get(id=id)
            return CharacterType.from_model(c)
        except Character.DoesNotExist:
            return None

    character: Optional[CharacterType] = strawberry.field(resolver=resolve_character)

    def resolve_movies(
        self, title: Optional[str] = None, limit: int = DEFAULT_PAGE_SIZE, offset: int = 0
    ) -> List[MovieType]:
        """Return movies, optionally filtering by `title` (case-insensitive contains)."""
        qs = Movie.objects.all()
        if title:
            qs = qs.filter(title__icontains=title)
        return [MovieType.from_model(m) for m in paginate(qs, limit, offset)]

    movies: List[MovieType] = strawberry.field(resolver=resolve_movies)

    def resolve_movie(self, id: int) -> Optional[MovieType]:
        try:
            m = Movie.objects.get(id=id)
            return MovieType.from_model(m)
        except Movie.DoesNotExist:
            return None

    movie: Optional[MovieType] = strawberry.field(resolver=resolve_movie)

    def resolve_planets(self, limit: int = DEFAULT_PAGE_SIZE, offset: int = 0) -> List[PlanetType]:
        qs = Planet.objects.all()
        return [PlanetType.from_model(p) for p in paginate(qs, limit, offset)]

    planets: List[PlanetType] = strawberry.field(resolver=resolve_planets)

    def resolve_planet(self, id: int) -> Optional[PlanetType]:
        try:
            p = Planet.objects.get(id=id)
            return PlanetType.from_model(p)
        except Planet.DoesNotExist:
            return None

    planet: Optional[PlanetType] = strawberry.field(resolver=resolve_planet)


schema = strawberry.Schema(query=Query)
