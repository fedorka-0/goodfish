from django.contrib import admin
from rooms.models import Room, RoomImage, BookedDate

# Register your models here.


class RoomImageInline(admin.TabularInline):
    model = RoomImage
    extra = 1


class BookedDateInline(admin.TabularInline):
    model = BookedDate
    extra = 1


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['name', 'room_count', 'price_adult', 'price_child']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [RoomImageInline, BookedDateInline]
