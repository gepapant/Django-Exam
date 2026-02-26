from django.contrib import admin
from .models import MovieType, Director, Movie, Review


admin.site.register(MovieType)
admin.site.register(Director)
admin.site.register(Movie)
admin.site.register(Review)