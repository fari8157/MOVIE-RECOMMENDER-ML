from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .utils import recommend, get_all_movies

def home(request):
    movies = get_all_movies()
    return render(request, "home.html", {
        "movies": movies
    })

def get_recommendations(request):
    if request.method == "POST":
        data = json.loads(request.body)
        movie_name = data.get("movie")
        if movie_name:
            recs = recommend(movie_name)
            return JsonResponse({"recommendations": recs})
    return JsonResponse({"recommendations": []})