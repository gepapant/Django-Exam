from django.conf import settings
from django.db import models
from django.utils import timezone

class MovieType(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name


class Director(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    birth_date = models.DateField()
    biography = models.TextField()
    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Movie(models.Model):
    title = models.CharField(max_length=200)
    duration = models.IntegerField()
    movie_type = models.ForeignKey(MovieType, on_delete=models.CASCADE)
    release_date = models.DateField()
    imdb_url = models.URLField()
    image = models.ImageField(upload_to='blog/')
    imdb_rating = models.FloatField()
    summary = models.TextField()
    director = models.ForeignKey(Director, on_delete=models.CASCADE)
    def __str__(self):
        return self.title


class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    review_text = models.TextField()
    rating = models.IntegerField()
    def __str__(self):
        return self.movie.title
