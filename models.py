from django.db import models


class Item(models.Model):
    sku = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=120)
    quantity = models.IntegerField(default=0)
    reorder_level = models.PositiveIntegerField(default=5)

    class Meta:
        ordering = ["name"]

    @property
    def is_low(self):
        return self.quantity <= self.reorder_level

    def __str__(self):
        return f"{self.sku} {self.name}"


class StockMovement(models.Model):
    IN, OUT = "in", "out"
    KIND_CHOICES = [(IN, "Stock in"), (OUT, "Stock out")]

    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name="movements")
    kind = models.CharField(max_length=3, choices=KIND_CHOICES)
    amount = models.PositiveIntegerField()
    note = models.CharField(max_length=200, blank=True)
    created = models.DateTimeField(auto_now_add=True)

    def apply(self):
        """Update the item's quantity. Raises ValueError if stock would go negative."""
        change = self.amount if self.kind == self.IN else -self.amount
        if self.item.quantity + change < 0:
            raise ValueError("Not enough stock")
        self.item.quantity += change
        self.item.save(update_fields=["quantity"])
