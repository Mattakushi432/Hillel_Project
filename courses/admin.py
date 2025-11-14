from django.contrib import admin
from .models import ProgrammingLanguage, Course, Lesson, Exercise, UserProgress, ExerciseSubmission


@admin.register(ProgrammingLanguage)
class ProgrammingLanguageAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    prepopulated_fields = {'slug': ('name',)}


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1
    fields = ['title', 'slug', 'order', 'duration_minutes']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'language', 'difficulty', 'is_published', 'created_at']
    list_filter = ['language', 'difficulty', 'is_published']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [LessonInline]


class ExerciseInline(admin.TabularInline):
    model = Exercise
    extra = 1
    fields = ['title', 'order']


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order', 'duration_minutes']
    list_filter = ['course']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ExerciseInline]


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ['title', 'lesson', 'order']
    list_filter = ['lesson__course']


@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'lesson', 'completed', 'completed_at']
    list_filter = ['completed', 'lesson__course']


@admin.register(ExerciseSubmission)
class ExerciseSubmissionAdmin(admin.ModelAdmin):
    list_display = ['user', 'exercise', 'is_correct', 'submitted_at']
    list_filter = ['is_correct', 'exercise__lesson__course']
    readonly_fields = ['submitted_at']
    search_fields = ['user__username', 'exercise__title']
