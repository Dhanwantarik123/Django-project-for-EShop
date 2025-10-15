from django.db import models

# Product model
class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

# Order model
class Order(models.Model):
    customer_name = models.CharField(max_length=200)
    address = models.TextField()
    city = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    products = models.ManyToManyField(Product)
    order_date = models.DateTimeField('date ordered', auto_now_add=True)

    def __str__(self):
        return f"Order by {self.customer_name}"
