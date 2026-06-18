from django.db import models
from django.utils import timezone
import random


class Parcel(models.Model):

    STATUS_CHOICES = [
        (0, "Enregistré"),
        (1, "En cours"),
        (2, "Livré"),
    ]

    tracking_number = models.CharField(max_length=20, unique=True)
    adress_dep = models.CharField(max_length=100)
    adress_arr = models.CharField(max_length=100)
    weight = models.IntegerField()

    status = models.IntegerField(choices=STATUS_CHOICES, default=0)

    date = models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):
        if not self.tracking_number:
            self.tracking_number = "FR" + str(random.randint(100000, 999999))
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.tracking_number}"