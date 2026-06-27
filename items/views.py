from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Item
from .forms import ItemForm

@login_required
def add_item(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        Item.objects.create(user=request.user,title=title,description=description)
        return redirect("item_list")
    return render(request, "items/add_item.html")

@login_required
def list_items(request):
    items = Item.objects.filter(user=request.user)
    return render(request, 'items/item_list.html', {'items': items})

@login_required
def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk, user=request.user)
    return render(request, 'items/detail_item.html', {'item': item})

@login_required
def edit_item(request, pk):
    item = get_object_or_404(Item, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Item updated successfully.')
            return redirect('detail', pk=pk)
    else:
        form = ItemForm(instance=item)
    return render(request, 'items/add_item.html', {'form': form,'item':item})

@login_required
def delete_item(request, pk):
    item = get_object_or_404(Item, pk=pk, user=request.user)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Item deleted.')
        return redirect('item_list')
    return render(request, 'items/delete_item.html', {'item': item})

