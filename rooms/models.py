from django.db import models

# Create your models here.


class Room(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название номера')
    slug = models.SlugField(unique=True, verbose_name='Слаг для ссылки')
    room_count = models.PositiveIntegerField(verbose_name='Количество комнат')
    price_adult = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена на взрослого в сутки')
    price_child = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена на ребенка в сутки')
    main_image = models.ImageField(upload_to='rooms', blank=True, verbose_name='Главное фото (для карточки)')
    description = models.TextField(blank=True, verbose_name='Подробное описание номера')

    class Meta:
        verbose_name = 'Номер'
        verbose_name_plural = 'Номера'
        ordering = ['id']

    def __str__(self):
        return self.name


class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='images', verbose_name='Номер')
    image = models.ImageField(upload_to='rooms', verbose_name='Фотография комнаты')

    class Meta:
        verbose_name = 'Фото номера'
        verbose_name_plural = 'Фотографии номера'

    def __str__(self):
        return f'Фото номера {self.room.name}'


class BookedDate(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='booked_dates', verbose_name='Номер')
    date = models.DateField(verbose_name='Забронированная дата')

    class Meta:
        verbose_name = 'Забронированная дата'
        verbose_name_plural = 'Забронированные даты'
        ordering = ['date']
        unique_together = ['room', 'date']

    def __str__(self):
        return f'{self.room.name}: {self.date}'
