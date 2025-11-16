from django.db import models
from django.conf import settings
from domain.models.tariff import Tariff
from domain.models.address import Address


class Contract(models.Model):
    STATUS = [
        ('active', 'Active'),
        ('paused', 'Paused'),
        ('closed', 'Closed')
    ]

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='contracts'
    )

    tariff = models.ForeignKey(
        Tariff,
        on_delete=models.PROTECT,
        related_name='contracts'
    )

    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    status = models.CharField(max_length=10, choices=STATUS, default='active')

    address = models.ForeignKey(
        Address,
        on_delete=models.PROTECT,
        related_name='contracts'
    )
    
    is_paid = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.tariff.name} ({self.status})"