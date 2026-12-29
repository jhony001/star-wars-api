from django.core.management import call_command
from django.test import TestCase
from core.models import Character, Planet, Movie


class SeedTest(TestCase):
    def test_seed_is_repeatable_and_preserves_existing_records(self):
        extra = Planet.objects.create(name="Custom planet", climate="Cold")
        call_command("seed_sample_data", verbosity=0)
        counts = (Planet.objects.count(), Movie.objects.count(), Character.objects.count())
        call_command("seed_sample_data", verbosity=0)
        self.assertEqual(counts, (Planet.objects.count(), Movie.objects.count(), Character.objects.count()))
        self.assertTrue(Planet.objects.filter(pk=extra.pk, climate="Cold").exists())
