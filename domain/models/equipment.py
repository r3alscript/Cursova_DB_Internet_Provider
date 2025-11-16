from django.db import models
from domain.models.contract import Contract


class Equipment(models.Model):
    TYPE_CHOICES = [
        ('ont', 'ONT'),
        ('onu', 'ONU'),
        ('router', 'Router')
    ]

    contract = models.ForeignKey(
        Contract,
        on_delete=models.CASCADE,
        related_name='equipment',
        null=True,
        blank=True
    )

    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    model = models.CharField(max_length=100)
    serial = models.CharField(max_length=120)

    issued_at = models.DateField()
    returned_at = models.DateField(null=True, blank=True)

    is_working = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.type} {self.model} ({self.serial})"
