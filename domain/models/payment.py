from django.db import models
from django.utils import timezone
from domain.models.invoice import Invoice


class Payment(models.Model):
    METHOD = [
        ('card', 'Card'),
        ('google_pay', 'Google Pay'),
        ('apple_pay', 'Apple Pay'),
        ('cash', 'Cash'),
    ]

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name='payments'
    )

    paid_at = models.DateTimeField(default=timezone.now)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=20, choices=METHOD)

    def __str__(self):
        return f"Payment #{self.id} — {self.amount} ₴"
