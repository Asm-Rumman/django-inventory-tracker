from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Item, StockMovement


def item_list(request):
    items = Item.objects.all()
    low_only = request.GET.get("low") == "1"
    if low_only:
        items = [i for i in items if i.is_low]
    return render(request, "inventory/list.html", {"items": items, "low_only": low_only})


@require_POST
def move_stock(request, pk):
    item = get_object_or_404(Item, pk=pk)
    kind = request.POST.get("kind")
    try:
        amount = int(request.POST.get("amount", "0"))
    except ValueError:
        amount = 0
    if kind not in (StockMovement.IN, StockMovement.OUT) or amount <= 0:
        messages.error(request, "Choose stock in/out and a positive amount.")
        return redirect("inventory:list")
    movement = StockMovement(item=item, kind=kind, amount=amount, note=request.POST.get("note", ""))
    try:
        with transaction.atomic():
            movement.apply()
            movement.save()
    except ValueError as exc:
        messages.error(request, str(exc))
    return redirect("inventory:list")
