from django.urls import path
from .views import list_items,item_detail,add_item, edit_item, delete_item

urlpatterns = [
    path('item_list/',list_items,name='item_list'),
    path('item_add/',add_item,name='item_add'),
    path('detail/<int:pk>/',item_detail, name='detail'),
    path('edit/<int:pk>/edit/',edit_item, name='edit'),
    path('delete/<int:pk>/delete/',delete_item, name='delete'),
]
