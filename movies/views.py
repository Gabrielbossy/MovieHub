from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def movie_list(request):
    movies = [
        {"id": 1, "title": "Avengers"},
        {"id": 2, "title": "Black Panther"},
        {"id": 3, "title": "Inception"}
    ]

    return render(request, 'movie_list.html', {'movies': movies})

def movie_detail(request, movie_id):
    details = {
        1: {
            "title": "Avengers",
            "description": "Superheroes save the world."
        },
        2: {
            "title": "Black Panther",
            "description": "King of Wakanda protects his nation."
        },
        3: {
            "title": "Inception",
            "description": "A dream within a dream."
        }
    }

    return render(
        request,
        'movie_detail.html',
        {'movie': details.get(movie_id)}
    )