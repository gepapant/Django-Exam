from django.shortcuts import render , get_object_or_404
from .models import Movie, MovieType


def home(request):
    return render(request, 'blog/home.html')


def about(request):
    return render(request, 'blog/about.html')


def movie_list(request):
    movies = Movie.objects.all().order_by('title')
    title = request.GET.get('title')
    movie_type = request.GET.get('type')
    if title:
        movies = movies.filter(title__icontains=title)
    if movie_type:
        movies = movies.filter(movie_type__id=movie_type)
    return render(request, 'blog/movie_list.html', {
        'movies': movies,
        'types': MovieType.objects.all()
    })


def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, 'blog/movie_detail.html', {'movie': movie})
