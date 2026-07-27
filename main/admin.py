from django.contrib import admin
from main.models import GalleryPhoto, AboutText, SiteSettings

# Register your models here.


@admin.register(GalleryPhoto)
class GalleryPhotoAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'image']
    list_editable = ['order']


@admin.register(AboutText)
class AboutTextAdmin(admin.ModelAdmin):
    list_display = ['title']


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['phone', 'address']
