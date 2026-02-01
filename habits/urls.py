from django.urls import path
from .views import habit_list, complete_habit

urlpatterns = [
    path('', habit_list, name='habit_list'),
    path('complete/<int:habit_id>/', complete_habit, name='complete_habit'),
]
