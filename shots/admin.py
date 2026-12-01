from django.contrib import admin
from .models import Shot

@admin.register(Shot)
class ShotAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'designer_name',
        'likes',
        'created_at'
    )

    search_fields = (
        'title',
        'designer_name'
    )