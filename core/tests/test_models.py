from django.test import TestCase
from core.models import Planet, Movie, Character

class ModelTest(TestCase):
    def test_character_movie_relation(self):
        movie = Movie.objects.create(
            title="A New Hope",
            opening_crawl="It is a period of civil war...",
            director="George Lucas",
            producers="Gary Kurtz",
            release_date="1977-05-25"
        )
        char = Character.objects.create(name="Luke Skywalker")
        char.movies.add(movie)
        self.assertIn(movie, char.movies.all())
