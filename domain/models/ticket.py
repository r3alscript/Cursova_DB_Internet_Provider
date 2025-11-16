from django.db import models
from django.conf import settings
from domain.models.contract import Contract


class Ticket(models.Model):
    STATUS = [
        ('open', 'Open'),
        ('in_progress', 'In progress'),
        ('closed', 'Closed')
    ]

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tickets'
    )

    contract = models.ForeignKey(
        Contract,
        on_delete=models.CASCADE,
        related_name='tickets'
    )

    topic = models.CharField(max_length=255)
    text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(max_length=20, choices=STATUS, default='open')

    def __str__(self):
        return f"{self.topic} ({self.status})"
