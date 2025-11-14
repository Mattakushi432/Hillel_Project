from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProgrammingLanguageViewSet, 
    CourseViewSet, 
    LessonViewSet, 
    ExerciseViewSet,
    submit_exercise
)

router = DefaultRouter()
router.register(r'languages', ProgrammingLanguageViewSet, basename='language')
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'lessons', LessonViewSet, basename='lesson')
router.register(r'exercises', ExerciseViewSet, basename='exercise')

urlpatterns = [
    path('', include(router.urls)),
    path('submit-exercise/', submit_exercise, name='submit_exercise'),
]
