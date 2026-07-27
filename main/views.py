from django.shortcuts import render
from main.models import GalleryPhoto, AboutText
from rooms.models import Room
from boats.models import Boat

# Create your views here.


def index(request):
    """Главная страница: галерея фото базы и описание ландшафта."""
    photos = GalleryPhoto.objects.all()
    about = AboutText.objects.first()
    return render(request, 'main/index.html', {'photos': photos, 'about': about})


def services(request):
    """Страница услуг: аренда номеров и лодок."""
    rooms = Room.objects.all()
    boats = Boat.objects.all()
    return render(request, 'main/services.html', {'rooms': rooms, 'boats': boats})
