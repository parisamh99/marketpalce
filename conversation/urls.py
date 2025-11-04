from django.urls import path
from .views import detail,inbox,new_conversation

app_name='conversation'

urlpatterns = [
    path('',inbox,name='inbox'),
    path('<int:pk>/',detail,name='detail'),
    path('new/<int:pk>/',new_conversation,name='new')

]