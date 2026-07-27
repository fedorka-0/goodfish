from django.contrib import admin
from boats.models import Boat, BoatImage, BookedDate

# Register your models here.


class BoatImageInline(admin.TabularInline):
    model = BoatImage
    extra = 1


class BookedDateInline(admin.TabularInline):
    model = BookedDate
    extra = 1


@admin.register(Boat)
class BoatAdmin(admin.ModelAdmin):
    list_display = ['name', 'seats', 'price_hour']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [BoatImageInline, BookedDateInline]
