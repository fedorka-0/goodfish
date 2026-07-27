from django.db import models

# Create your models here.


class GalleryPhoto(models.Model):
    """Фото базы для главной страницы. Каждое фото выводится в рамочке."""
    image = models.ImageField(upload_to='gallery', blank=True, verbose_name='Фотография')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок показа')

    class Meta:
        verbose_name = 'Фото базы'
        verbose_name_plural = 'Фотографии базы'
        ordering = ['order', 'id']

    def __str__(self):
        return f'Фото базы №{self.pk}'


class AboutText(models.Model):
    """Краткое описание ландшафта под галереей фото. Обычно используется одна запись."""
    title = models.CharField(max_length=150, blank=True, verbose_name='Заголовок')
    text = models.TextField(blank=True, verbose_name='Текст описания')

    class Meta:
        verbose_name = 'Описание базы'
        verbose_name_plural = 'Описание базы'

    def __str__(self):
        return self.title or 'Описание базы'


class SiteSettings(models.Model):
    """Общие настройки сайта. Используется одна запись."""
    phone = models.CharField(max_length=30, blank=True, verbose_name='Телефон для связи и бронирования')
    address = models.CharField(max_length=200, blank=True, verbose_name='Адрес базы')

    class Meta:
        verbose_name = 'Настройки сайта'
        verbose_name_plural = 'Настройки сайта'

    def __str__(self):
        return 'Настройки сайта'
