from django.db import models
from django.core.validators import MinValueValidator

# Create your models here.


class Order(models.Model):
    year = models.IntegerField()
    series = models.CharField(max_length=1)
    number = models.CharField(max_length=6)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["year", "series", "number"],
                name="unq_order"
            )
        ]
    

class OrderLine(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.RESTRICT,
        related_name="lines")
    position = models.IntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["order", "position"],
                name="unq_order_line"
            )
        ]