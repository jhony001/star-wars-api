"""Experimental write resolvers; intentionally not registered in the public schema.

Use the authenticated Django admin to modify records.
"""
import strawberry
from .models import Character, Movie, Planet
from .schema import CharacterType, MovieType, PlanetType
from datetime import date
from django.db import transaction

@strawberry.type
class Mutation:

    @strawberry.mutation
    def add_character(self, name: str, height: str = '', mass: str = '', gender: str = '') -> CharacterType:
        obj = Character.objects.create(
            name=name, height=height, mass=mass, gender=gender
        )
        return CharacterType.from_model(obj)

    @strawberry.mutation
    def add_planet(self, name: str, climate: str = '', terrain: str = '') -> PlanetType:
        obj = Planet.objects.create(name=name, climate=climate, terrain=terrain)
        return PlanetType.from_model(obj)

    @strawberry.mutation
    @transaction.atomic
    def add_movie(self, title: str, opening_crawl: str, director: str, producers: str, release_date: str, planets_ids: list[int] | None = None) -> MovieType:
        movie = Movie.objects.create(
            title=title,
            opening_crawl=opening_crawl,
            director=director,
            producers=producers,
            release_date=date.fromisoformat(release_date)
        )
        if planets_ids:
            movie.planets.set(planets_ids)
        return MovieType.from_model(movie)
