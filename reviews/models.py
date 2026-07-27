from django.conf import settings
from django.db import models
from rooms.models import Room
from boats.models import Boat

# Create your models here.


class Review(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, blank=True, verbose_name='Пользователь',
    )
    author_name = models.CharField(max_length=100, blank=True, verbose_name='Имя гостя (если без регистрации)')
    room = models.ForeignKey(
        Room, on_delete=models.CASCADE, null=True, blank=True,
        related_name='reviews', verbose_name='Номер',
    )
    boat = models.ForeignKey(
        Boat, on_delete=models.CASCADE, null=True, blank=True,
        related_name='reviews', verbose_name='Лодка',
    )
    text = models.TextField(verbose_name='Текст отзыва')
    rating = models.PositiveSmallIntegerField(
        null=True, blank=True, verbose_name='Оценка в звездах (только для зарегистрированных)',
    )
    date_created = models.DateTimeField(auto_now_add=True, verbose_name='Дата отзыва')

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-date_created']

    def display_name(self):
        if self.user:
            return self.user.username
        return self.author_name or 'Гость'

    def __str__(self):
        return f'Отзыв от {self.display_name()}'
