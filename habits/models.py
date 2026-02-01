from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Habit(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200, verbose_name="Привычка")
    description = models.TextField(blank=True, verbose_name="Описание")
    xp_reward = models.PositiveIntegerField(default=10, verbose_name="XP за выполнение")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class HabitCompletion(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name='completions')
    completed_at = models.DateField(default=timezone.now)

    class Meta:
        # механизм защиты от "двойной прокачки" в день
        unique_together = ('habit', 'completed_at')

    def __str__(self):
        return f"{self.habit.name} выполнена {self.completed_at}"