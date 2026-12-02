from django.db import models

class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    food_item = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.FloatField()
    address = models.CharField(max_length=200)
    order_status = models.CharField(max_length=50)

    def __str__(self):
        return self.customer_name