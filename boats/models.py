from django.db import models

# Create your models here.


class Boat(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название лодки')
    slug = models.SlugField(unique=True, verbose_name='Слаг для ссылки')
    seats = models.PositiveIntegerField(verbose_name='Количество мест')
    price_hour = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена за час аренды')
    main_image = models.ImageField(upload_to='boats', blank=True, verbose_name='Главное фото (для карточки)')
    description = models.TextField(blank=True, verbose_name='Подробное описание лодки')

    class Meta:
        verbose_name = 'Лодка'
        verbose_name_plural = 'Лодки'
        ordering = ['id']

    def __str__(self):
        return self.name


class BoatImage(models.Model):
    boat = models.ForeignKey(Boat, on_delete=models.CASCADE, related_name='images', verbose_name='Лодка')
    image = models.ImageField(upload_to='boats', verbose_name='Фотография лодки')

    class Meta:
        verbose_name = 'Фото лодки'
        verbose_name_plural = 'Фотографии лодки'

    def __str__(self):
        return f'Фото лодки {self.boat.name}'


class BookedDate(models.Model):
    boat = models.ForeignKey(Boat, on_delete=models.CASCADE, related_name='booked_dates', verbose_name='Лодка')
    date = models.DateField(verbose_name='Забронированная дата')

    class Meta:
        verbose_name = 'Забронированная дата'
        verbose_name_plural = 'Забронированные даты'
        ordering = ['date']
        unique_together = ['boat', 'date']

    def __str__(self):
        return f'{self.boat.name}: {self.date}'
