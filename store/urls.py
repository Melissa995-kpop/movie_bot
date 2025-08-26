from django.urls import path
from . import views
from django.http import HttpResponse

urlpatterns = [
    path('', views.index, name="store_index"),
    path('movie/<str:code>/', views.movie_detail, name="movie_detail"),
]

def index(request):
    return HttpResponse("Store app ishlayapti ✅")
