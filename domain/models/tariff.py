from django.db import models


class Tariff(models.Model):

    class TariffType(models.TextChoices):
        APARTMENT = "apartment", "Квартирний"
        PRIVATE = "private", "Приватний сектор"
        BUSINESS = "business", "Бізнес"

    name = models.CharField(max_length=100, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    speed_mbps = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)

    type = models.CharField(
        max_length=20,
        choices=TariffType.choices,
        default=TariffType.APARTMENT
    )

    def get_speed_level(self):
        if self.speed_mbps <= 50:
            return "slow"
        elif self.speed_mbps <= 150:
            return "medium"
        elif self.speed_mbps <= 500:
            return "fast"
        else:
            return "extreme"

    def __str__(self):
        return self.name
