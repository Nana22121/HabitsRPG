from django.shortcuts import render, redirect
from django.db.models import Sum
from .models import Habit, HabitCompletion
from django.utils import timezone

def habit_list(request):
    habits = Habit.objects.filter(user=request.user)
    
    # Считаем XP
    total_xp = HabitCompletion.objects.filter(habit__user=request.user).aggregate(
        total=Sum('habit__xp_reward'))['total'] or 0
    
    level = 1
    temp_xp = total_xp
    xp_needed = 100  # Сколько нужно для перехода с 1 на 2 уровень
    complete = 100
    while temp_xp >= xp_needed:
        temp_xp -= xp_needed
        level += 1
        xp_needed += 50  # С каждым уровнем нужно на 50 XP больше, чем для предыдущего

    # Список выполненных сегодня привычек (чтобы скрыть кнопку "Выполнить")
    today_completed = HabitCompletion.objects.filter(
        habit__user=request.user, 
        completed_at=timezone.now().date()
    ).values_list('habit_id', flat=True)

    return render(request, 'habits/index.html', {
        'habits': habits,
        'level': level,
        'xp': total_xp,
        'temp_xp': temp_xp,
        'xp_needed': xp_needed,
        'complete': complete,
        'today_completed': today_completed
    })

def complete_habit(request, habit_id):
    habit = Habit.objects.get(id=habit_id, user=request.user)
    HabitCompletion.objects.get_or_create(habit=habit, completed_at=timezone.now().date())
    return redirect('habit_list')
