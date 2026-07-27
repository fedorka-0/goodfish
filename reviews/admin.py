from django.contrib import admin
from reviews.models import Review

# Register your models here.


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['display_name', 'room', 'boat', 'rating', 'date_created']
    list_filter = ['room', 'boat']
