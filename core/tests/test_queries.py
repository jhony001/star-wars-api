from django.test import TestCase
from strawberry.test import GraphQLTestClient
from starwars_api.schema import schema
from core.models import Character

class QueryTest(TestCase):
    def setUp(self):
        self.client = GraphQLTestClient(schema)
        Character.objects.create(name="Luke Skywalker")
        Character.objects.create(name="Leia Organa")

    def test_filter_by_name(self):
        res = self.client.query('''
            query {
                characters(name: "Luke") {
                    name
                }
            }
        ''')
        assert res.data["characters"] == [{"name": "Luke Skywalker"}]
