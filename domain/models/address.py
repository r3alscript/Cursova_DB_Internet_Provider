from django.db import models
from django.conf import settings


class Address(models.Model):
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='addresses'
    )
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=150)
    house = models.CharField(max_length=50)
    apt = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        if self.apt:
            return f"{self.city}, {self.street} {self.house}, кв. {self.apt}"
        return f"{self.city}, {self.street} {self.house}"