from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    """Профиль пользователя"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(blank=True, verbose_name='О себе')
    birth_date = models.DateField(null=True, blank=True, verbose_name='Дата рождения')
    location = models.CharField(max_length=100, blank=True, verbose_name='Город')
    website = models.URLField(blank=True, verbose_name='Веб-сайт')
    github = models.CharField(max_length=100, blank=True, verbose_name='GitHub')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Профиль пользователя'
        verbose_name_plural = 'Профили пользователей'

    def __str__(self):
        return f"Профиль {self.user.username}"

    def get_completed_lessons_count(self):
        """Количество завершённых уроков"""
        from courses.models import UserProgress
        return UserProgress.objects.filter(user=self.user, completed=True).count()

    def get_courses_in_progress(self):
        """Курсы в процессе изучения"""
        from courses.models import UserProgress, Course
        lesson_ids = UserProgress.objects.filter(user=self.user).values_list('lesson_id', flat=True)
        course_ids = set()
        for lesson_id in lesson_ids:
            from courses.models import Lesson
            lesson = Lesson.objects.filter(id=lesson_id).first()
            if lesson:
                course_ids.add(lesson.course_id)
        return Course.objects.filter(id__in=course_ids)


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Автоматически создаём профиль при создании пользователя"""
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Сохраняем профиль при сохранении пользователя"""
    if hasattr(instance, 'profile'):
        instance.profile.save()
