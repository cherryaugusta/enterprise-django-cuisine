from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Cuisine


@admin.register(Cuisine)
class CuisineAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "author",
        "type",
        "catg",
        "status",
        "publish",
    )
    list_filter = (
        "status",
        "type",
        "catg",
        "publish",
    )
    search_fields = (
        "name",
        "desc",
    )
    prepopulated_fields = {
        "slug": ("name",)
    }
    raw_id_fields = ("author",)
    date_hierarchy = "publish"
    ordering = ("status", "-publish")
