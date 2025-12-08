import strawberry
from .models import Character, Movie, Planet
from .schema import CharacterType, MovieType, PlanetType

@strawberry.type
class Mutation:

    @strawberry.mutation
    def add_character(self, name: str, height: str = '', mass: str = '', gender: str = '') -> CharacterType:
        obj = Character.objects.create(
            name=name, height=height, mass=mass, gender=gender
        )
        return obj

    @strawberry.mutation
    def add_planet(self, name: str, climate: str = '', terrain: str = '') -> PlanetType:
        obj = Planet.objects.create(name=name, climate=climate, terrain=terrain)
        return obj

    @strawberry.mutation
    def add_movie(self, title: str, opening_crawl: str, director: str, producers: str, release_date: str, planets_ids: list[int] = []) -> MovieType:
        movie = Movie.objects.create(
            title=title,
            opening_crawl=opening_crawl,
            director=director,
            producers=producers,
            release_date=release_date
        )
        if planets_ids:
            movie.planets.set(planets_ids)
        return movie
