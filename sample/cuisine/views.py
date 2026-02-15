from django.shortcuts import render, get_object_or_404
from .models import Cuisine


def cuisine_list(request):
    cuisines = Cuisine.objects.filter(status="published")
    return render(request, "cuisine/cuisine_list.html", {
        "cuisines": cuisines
    })


def cuisine_detail(request, year, month, day, slug):
    cuisine = get_object_or_404(
        Cuisine,
        slug=slug,
        status="published",
        publish__year=year,
        publish__month=month,
        publish__day=day,
    )
    return render(request, "cuisine/cuisine_detail.html", {
        "cuisine": cuisine
    })
