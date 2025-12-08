from django.core.management.base import BaseCommand
from django.db import transaction
from datetime import date


class Command(BaseCommand):
    help = "Create sample data for development (planets, movies, characters)."

    def handle(self, *args, **options):
        from core.models import Planet, Movie, Character

        with transaction.atomic():
            self.stdout.write('Removing existing sample objects (if any)...')
            # Remove M2M and objects to avoid duplicates on repeated runs
            Character.objects.all().delete()
            Movie.objects.all().delete()
            Planet.objects.all().delete()

            self.stdout.write('Creating planets...')
            tatooine = Planet.objects.create(name='Tatooine', climate='Arid', terrain='Desert')
            alderaan = Planet.objects.create(name='Alderaan', climate='Temperate', terrain='Plains')
            naboo = Planet.objects.create(name='Naboo', climate='Temperate', terrain='Lush')

            self.stdout.write('Creating movies...')
            an = Movie.objects.create(
                title='A New Hope',
                opening_crawl='It is a period of civil war...',
                director='George Lucas',
                producers='Gary Kurtz, Rick McCallum',
                release_date=date(1977, 5, 25),
            )
            esb = Movie.objects.create(
                title='The Empire Strikes Back',
                opening_crawl='It is a dark time for the Rebellion...',
                director='Irvin Kershner',
                producers='Gary Kurtz, George Lucas',
                release_date=date(1980, 5, 21),
            )

            self.stdout.write('Linking movies to planets...')
            an.planets.add(tatooine, alderaan)
            esb.planets.add(tatooine, naboo)

            self.stdout.write('Creating characters...')
            luke = Character.objects.create(name='Luke Skywalker', height='172', mass='77', gender='male')
            leia = Character.objects.create(name='Leia Organa', height='150', mass='49', gender='female')
            vader = Character.objects.create(name='Darth Vader', height='202', mass='136', gender='male')
            # set homeworlds
            luke.homeworld = tatooine
            leia.homeworld = alderaan
            vader.homeworld = tatooine
            luke.save()
            leia.save()
            vader.save()
            self.stdout.write('Linking characters to movies...')
            # Character.movies is the declared M2M field; use it to add movies
            luke.movies.add(an, esb)
            leia.movies.add(an)
            vader.movies.add(an, esb)

            self.stdout.write(self.style.SUCCESS('Sample data created:'))
            self.stdout.write(f'  Planets: {Planet.objects.count()}')
            self.stdout.write(f'  Movies: {Movie.objects.count()}')
            self.stdout.write(f'  Characters: {Character.objects.count()}')
