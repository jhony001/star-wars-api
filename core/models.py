from django.db import models

class Planet(models.Model):
    name = models.CharField(max_length=120, unique=True)
    climate = models.CharField(max_length=200, blank=True)
    terrain = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200, unique=True)
    opening_crawl = models.TextField()
    director = models.CharField(max_length=120)
    producers = models.CharField(max_length=300)
    release_date = models.DateField()
    planets = models.ManyToManyField(Planet, related_name='movies', blank=True)

    def __str__(self):
        return self.title

class Character(models.Model):
    name = models.CharField(max_length=120)
    height = models.CharField(max_length=10, blank=True)
    mass = models.CharField(max_length=10, blank=True)
    gender = models.CharField(max_length=20, blank=True)
    homeworld = models.ForeignKey(
        Planet,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='residents'
    )
    movies = models.ManyToManyField(Movie, related_name='characters', blank=True)

    def __str__(self):
        return self.name
