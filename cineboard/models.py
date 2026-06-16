from django.db import models
from django.contrib.auth.models import User


class Genre(models.Model):
    name = models.CharField(max_length=100, verbose_name="Жанр")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"


class Film(models.Model):
    title       = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    photo       = models.ImageField(upload_to='films/', blank=True, null=True, verbose_name="Постер")
    year        = models.PositiveIntegerField(verbose_name="Год выпуска")
    director    = models.CharField(max_length=200, verbose_name="Режиссёр")
    country     = models.CharField(max_length=100, verbose_name="Страна")
    duration    = models.PositiveIntegerField(verbose_name="Длительность (мин)")
    rating      = models.DecimalField(max_digits=3, decimal_places=1, verbose_name="Рейтинг (1-10)")
    genre       = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, verbose_name="Жанр")
    language    = models.CharField(max_length=100, verbose_name="Язык")
    budget      = models.BigIntegerField(blank=True, null=True, verbose_name="Бюджет ($)")
    author      = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Добавил")
    created_at  = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Фильм"
        verbose_name_plural = "Фильмы"
        ordering = ['-created_at']
