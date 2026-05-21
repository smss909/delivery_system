from django.db import models

STATUS_CHOICES = [
    ('Pending', 'قيد الانتظار'),
    ('Delivered', 'تم التوصيل'),
    ('Cancelled', 'ملغي'),
]
class Delivery(models.Model):

    customer_name = models.CharField(max_length=100)

    address = models.CharField(max_length=200)

    phone = models.CharField(max_length=20)

    item_name = models.CharField(max_length=100)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    def __str__(self):
        return self.customer_name
    

