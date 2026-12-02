# Ex02 Django ORM Web Application
# Date:03/11/2026
# AIM
To develop a Django application to store and retrieve data for Food orders database using Object Relational Mapping(ORM).

# DESIGN STEPS
## STEP 1:
Clone the problem from GitHub

## STEP 2:
Create a new app in Django project

## STEP 3:
Enter the code for admin.py and models.py

## STEP 4:
Execute Django admin and create details for Orders.

# PROGRAM:
models.py
```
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
```
admin py
```
from django.contrib import admin
from .models import Order

admin.site.register(Order)
```
# OUTPUT:
![alt text](<ORM/Screenshot 2026-12-02 102926.png>)
# RESULT
Thus the program for creating a database using ORM hass been executed successfully
