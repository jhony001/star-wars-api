from django.test import TestCase
from core.models import Character
from core.schema import schema


class PublicSchemaReadOnlyTest(TestCase):
    def test_public_schema_has_no_mutation_type(self):
        result = schema.execute_sync("{ __schema { mutationType { name } } }")
        self.assertIsNone(result.errors)
        self.assertIsNone(result.data["__schema"]["mutationType"])

    def test_mutation_does_not_write_data(self):
        result = schema.execute_sync('mutation { addCharacter(name: "Example") { name } }')
        self.assertTrue(result.errors)
        self.assertIsNone(result.data)
        self.assertFalse(Character.objects.exists())

    def test_anonymous_http_mutation_is_rejected(self):
        response = self.client.post(
            "/graphql/",
            {"query": 'mutation { addCharacter(name: "Example") { name } }'},
            content_type="application/json",
        )
        self.assertIn(response.status_code, (200, 400))
        self.assertTrue(response.json().get("errors"))
        self.assertFalse(Character.objects.exists())
