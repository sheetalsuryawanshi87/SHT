from django.db import models

class Purchase(models.Model):
    item_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item_name} - {self.quantity} pcs at ${self.price}"
    
    class Meta:
        ordering = ['-purchase_date']
