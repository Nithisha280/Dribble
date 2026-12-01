from django.shortcuts import render
from django.db.models import Q
from .models import Shot

def home(request):

    query = request.GET.get('q', '')

    shots = Shot.objects.all()

    if query:
        shots = shots.filter(
            Q(title__icontains=query) |
            Q(designer_name__icontains=query)
        )

    return render(
        request,
        'shots/home.html',
        {
            'shots': shots,
            'query': query
        }
    )