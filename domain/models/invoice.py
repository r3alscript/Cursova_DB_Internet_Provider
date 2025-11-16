from django.db import models
from django.utils import timezone
from domain.models.contract import Contract


class Invoice(models.Model):
    STATUS = [
        ('unpaid', 'Unpaid'),
        ('partial', 'Partial'),
        ('paid', 'Paid'),
    ]

    contract = models.ForeignKey(
        Contract,
        on_delete=models.CASCADE,
        related_name='invoices'
    )

    periodMonth = models.PositiveSmallIntegerField()   

    periodYear = models.PositiveSmallIntegerField()   

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(max_length=10, choices=STATUS, default='unpaid')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invoice {self.periodMonth}/{self.periodYear} — {self.contract.id}"
