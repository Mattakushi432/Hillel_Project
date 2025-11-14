from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from courses.models import UserProgress
from .forms import UserUpdateForm, ProfileUpdateForm


@login_required
def profile(request):
    """Профиль пользователя"""
    progress = UserProgress.objects.filter(user=request.user).select_related('lesson__course')
    completed_count = progress.filter(completed=True).count()
    
    # Курсы в процессе
    courses_in_progress = request.user.profile.get_courses_in_progress()
    
    context = {
        'progress': progress,
        'completed_count': completed_count,
        'courses_in_progress': courses_in_progress,
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def profile_edit(request):
    """Редактирование профиля"""
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=request.user.profile
        )
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Профиль успешно обновлён!')
            return redirect('profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)
    
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }
    return render(request, 'accounts/profile_edit.html', context)
