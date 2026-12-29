from django.core.management.base import BaseCommand
from django.db import transaction
from datetime import date


class Command(BaseCommand):
    help = "Create sample data for development (planets, movies, characters)."

    def handle(self, *args, **options):
        from core.models import Planet, Movie, Character

        with transaction.atomic():
            self.stdout.write('Creating planets...')
            tatooine = Planet.objects.get_or_create(name='Tatooine', defaults={'climate': 'Arid', 'terrain': 'Desert'})[0]
            alderaan = Planet.objects.get_or_create(name='Alderaan', defaults={'climate': 'Temperate', 'terrain': 'Plains'})[0]
            naboo = Planet.objects.get_or_create(name='Naboo', defaults={'climate': 'Temperate', 'terrain': 'Lush'})[0]

            self.stdout.write('Creating movies...')
            an = Movie.objects.get_or_create(
                title='A New Hope', defaults=dict(
                opening_crawl='It is a period of civil war...',
                director='George Lucas',
                producers='Gary Kurtz, Rick McCallum',
                release_date=date(1977, 5, 25),
            ))[0]
            esb = Movie.objects.get_or_create(
                title='The Empire Strikes Back', defaults=dict(
                opening_crawl='It is a dark time for the Rebellion...',
                director='Irvin Kershner',
                producers='Gary Kurtz, George Lucas',
                release_date=date(1980, 5, 21),
            ))[0]

            self.stdout.write('Linking movies to planets...')
            an.planets.add(tatooine, alderaan)
            esb.planets.add(tatooine, naboo)

            self.stdout.write('Creating characters...')
            def sample_character(name, **defaults):
                # Character names need not be unique; do not overwrite user-created records.
                existing = Character.objects.filter(name=name).order_by("pk").first()
                return existing or Character.objects.create(name=name, **defaults)

            luke = sample_character('Luke Skywalker', height='172', mass='77', gender='male', homeworld=tatooine)
            leia = sample_character('Leia Organa', height='150', mass='49', gender='female', homeworld=alderaan)
            vader = sample_character('Darth Vader', height='202', mass='136', gender='male', homeworld=tatooine)

            self.stdout.write('Linking characters to movies...')
            # Character.movies is the declared M2M field; use it to add movies
            luke.movies.add(an, esb)
            leia.movies.add(an)
            vader.movies.add(an, esb)

            self.stdout.write(self.style.SUCCESS('Sample data created:'))
            self.stdout.write(f'  Planets: {Planet.objects.count()}')
            self.stdout.write(f'  Movies: {Movie.objects.count()}')
            self.stdout.write(f'  Characters: {Character.objects.count()}')
