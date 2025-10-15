from django.contrib import admin
from .models import Product, Order  # import models

# Register the models
admin.site.register(Product)
admin.site.register(Order)
