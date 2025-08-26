from django.shortcuts import render, get_object_or_404
from .models import Movie
from django.http import HttpResponse
def movie_detail(request, code):
    movie = get_object_or_404(Movie, code=code)

    # Views sonini oshirish
    movie.views += 1
    movie.save()

    return render(request, "store/movie_detail.html", {"movie": movie})

def index(request):
    return HttpResponse("Store app ishlayapti ✅")
