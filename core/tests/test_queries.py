from django.test import TestCase
from core.models import Character, Movie, Planet
from core.schema import schema


class QueryTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.planet = Planet.objects.create(name="Tatooine")
        cls.movie = Movie.objects.create(
            title="A New Hope", opening_crawl="Sample text", director="Director",
            producers="Producer", release_date="1977-05-25",
        )
        cls.luke = Character.objects.create(name="Luke Skywalker", homeworld=cls.planet)
        cls.leia = Character.objects.create(name="Leia Organa")
        cls.luke.movies.add(cls.movie)
        cls.leia.movies.add(cls.movie)

    def execute(self, query, variables=None):
        result = schema.execute_sync(query, variable_values=variables)
        self.assertIsNone(result.errors, result.errors)
        return result.data

    def test_case_insensitive_filter_by_name(self):
        data = self.execute(
            'query($name: String) { characters(name: $name) { name } }',
            {"name": "lUkE"},
        )
        self.assertEqual(data["characters"], [{"name": "Luke Skywalker"}])

    def test_character_relations_without_n_plus_one(self):
        with self.assertNumQueries(2):
            data = self.execute("{ characters { name homeworld { name } movies { title } } }")
        self.assertEqual(data["characters"][0], {
            "name": "Luke Skywalker", "homeworld": {"name": "Tatooine"},
            "movies": [{"title": "A New Hope"}],
        })
        self.assertIsNone(data["characters"][1]["homeworld"])

    def test_detail_and_not_found(self):
        data = self.execute(
            "query($id: Int!) { character(id: $id) { id name } }",
            {"id": self.luke.pk},
        )
        self.assertEqual(data["character"], {"id": self.luke.pk, "name": "Luke Skywalker"})
        self.assertEqual(self.execute("{ character(id: 999999) { id } }"), {"character": None})

    def test_movies_and_planets(self):
        data = self.execute('{ movies(title: "hope") { title releaseDate } planets { name } }')
        self.assertEqual(data["movies"], [{"title": "A New Hope", "releaseDate": "1977-05-25"}])
        self.assertEqual(data["planets"], [{"name": "Tatooine"}])

    def test_pagination_and_invalid_limits(self):
        data = self.execute("{ characters(limit: 1, offset: 1) { name } }")
        self.assertEqual(data["characters"], [{"name": "Leia Organa"}])
        for query in ("{ characters(limit: 101) { id } }", "{ movies(offset: -1) { id } }",
                      "{ planets(limit: 0) { id } }"):
            with self.subTest(query=query):
                self.assertTrue(schema.execute_sync(query).errors)

    def test_http_graphql_endpoint(self):
        response = self.client.get("/graphql/", {"query": "{ characters { name } }"})
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertNotIn("errors", payload)
        self.assertEqual(len(payload["data"]["characters"]), 2)
