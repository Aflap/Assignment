from django.db import models

# Create your models here.
from django.db import models

class TopupOrder(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
        ('Completed', 'Completed'),
    ]

    game_uid = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_utr = models.CharField(max_length=255)
    payment_screenshot = models.ImageField(upload_to='screenshots/')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Top-up for {self.game_uid} - {self.status}"
