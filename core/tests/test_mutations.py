from django.test import TestCase
from strawberry.test import GraphQLTestClient
from starwars_api.schema import schema

class MutationTest(TestCase):
    def setUp(self):
        self.client = GraphQLTestClient(schema)

    def test_add_character(self):
        mutation = '''
        mutation {
            addCharacter(name: "Han Solo") {
                name
            }
        }
        '''
        res = self.client.query(mutation)
        assert res.data["addCharacter"]["name"] == "Han Solo"
