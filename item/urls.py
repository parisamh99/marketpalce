from django.urls import path
from .views import item,detail,edit,delete,new

app_name = 'item'

urlpatterns = [
    path('',item, name='items'),
    path('<int:pk>/',detail,name='detail'),
    path('<int:pk>/edit/',edit,name='edit'),
    path('<int:pk>/delete/',delete,name='delete'),
    path('new/',new,name='new')
    
]