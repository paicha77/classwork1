from django.db import models


class CustomItemManager(models.Manager):

    def expensive_items(self):
        return self.filter(price__gt=100)

    def cheap_items(self):
        return self.filter(price__lt=10)


class Item(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()

    objects = CustomItemManager()

    def __str__(self):
        return self.name