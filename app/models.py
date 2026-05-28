from django.db import models

class Singer(models.model):
    name = models.CharField()

class Place(models.Model):
    title = models.CharField('Название', max_length=200)
    date = models.CharField('Дата и время', max_length=100)
    img = models.ImageField('Постеры', upload_to="photo/")
    location = models.CharField('Локация', max_length=150)
    price = models.CharField('Цена', max_length=10000)
    singers = models.ManyToManyField(singer)