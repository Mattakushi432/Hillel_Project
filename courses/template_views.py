from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import ProgrammingLanguage, Course, Lesson


def home(request):
    """Главная страница"""
    languages = ProgrammingLanguage.objects.all()[:4]
    recent_courses = Course.objects.filter(is_published=True).select_related('language')[:3]
    
    context = {
        'languages': languages,
        'recent_courses': recent_courses,
    }
    return render(request, 'home.html', context)


def languages_list(request):
    """Список всех языков программирования"""
    languages = ProgrammingLanguage.objects.all()
    return render(request, 'languages.html', {'languages': languages})


def language_detail(request, slug):
    """Детальная страница языка с его курсами"""
    language = get_object_or_404(ProgrammingLanguage, slug=slug)
    courses = Course.objects.filter(
        language=language, 
        is_published=True
    ).prefetch_related('lessons')
    
    context = {
        'language': language,
        'courses': courses,
    }
    return render(request, 'language_detail.html', context)


def courses_list(request):
    """Список всех курсов с фильтрацией"""
    courses = Course.objects.filter(is_published=True).select_related('language').prefetch_related('lessons')
    
    # Фильтр по сложности
    difficulty = request.GET.get('difficulty')
    if difficulty:
        courses = courses.filter(difficulty=difficulty)
    
    return render(request, 'courses.html', {'courses': courses})


def course_detail(request, slug):
    """Детальная страница курса"""
    course = get_object_or_404(
        Course.objects.select_related('language').prefetch_related('lessons__exercises'),
        slug=slug,
        is_published=True
    )
    lessons = course.lessons.all().order_by('order')
    
    context = {
        'course': course,
        'lessons': lessons,
    }
    return render(request, 'course_detail.html', context)


def lesson_detail(request, slug):
    """Детальная страница урока"""
    lesson = get_object_or_404(
        Lesson.objects.select_related('course__language').prefetch_related('exercises'),
        slug=slug
    )
    
    # Получаем все уроки курса для навигации
    all_lessons = lesson.course.lessons.all().order_by('order')
    
    # Находим предыдущий и следующий уроки
    lesson_list = list(all_lessons)
    current_index = lesson_list.index(lesson)
    
    prev_lesson = lesson_list[current_index - 1] if current_index > 0 else None
    next_lesson = lesson_list[current_index + 1] if current_index < len(lesson_list) - 1 else None
    
    exercises = lesson.exercises.all().order_by('order')
    
    context = {
        'lesson': lesson,
        'exercises': exercises,
        'all_lessons': all_lessons,
        'prev_lesson': prev_lesson,
        'next_lesson': next_lesson,
    }
    return render(request, 'lesson_detail.html', context)
