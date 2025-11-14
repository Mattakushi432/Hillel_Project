from rest_framework import viewsets, filters, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import ProgrammingLanguage, Course, Lesson, Exercise, ExerciseSubmission
from .serializers import (
    ProgrammingLanguageSerializer,
    CourseListSerializer,
    CourseDetailSerializer,
    LessonSerializer,
    ExerciseSerializer
)
import json


class ProgrammingLanguageViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ProgrammingLanguage.objects.all()
    serializer_class = ProgrammingLanguageSerializer
    lookup_field = 'slug'


class CourseViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Course.objects.filter(is_published=True).select_related('language')
    lookup_field = 'slug'
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'title']

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CourseDetailSerializer
        return CourseListSerializer

    @action(detail=False, methods=['get'])
    def by_language(self, request):
        language_slug = request.query_params.get('language')
        if language_slug:
            courses = self.queryset.filter(language__slug=language_slug)
            serializer = self.get_serializer(courses, many=True)
            return Response(serializer.data)
        return Response({'error': 'Language parameter required'}, status=400)


class LessonViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Lesson.objects.select_related('course').prefetch_related('exercises')
    serializer_class = LessonSerializer
    lookup_field = 'slug'

    def get_queryset(self):
        queryset = super().get_queryset()
        course_slug = self.request.query_params.get('course')
        if course_slug:
            queryset = queryset.filter(course__slug=course_slug)
        return queryset


class ExerciseViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Exercise.objects.select_related('lesson')
    serializer_class = ExerciseSerializer


@api_view(['POST'])
def submit_exercise(request):
    """Проверка решения упражнения"""
    try:
        data = json.loads(request.body)
        exercise_id = data.get('exercise_id')
        user_code = data.get('code', '').strip()
        
        if not exercise_id or not user_code:
            return Response(
                {'error': 'Необходимо указать exercise_id и code'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        exercise = Exercise.objects.get(id=exercise_id)
        
        # Простая проверка: сравниваем код с решением (без пробелов)
        solution_normalized = ''.join(exercise.solution.split())
        user_code_normalized = ''.join(user_code.split())
        is_correct = solution_normalized == user_code_normalized
        
        # Сохраняем ответ пользователя (если авторизован)
        if request.user.is_authenticated:
            ExerciseSubmission.objects.create(
                user=request.user,
                exercise=exercise,
                code=user_code,
                is_correct=is_correct
            )
        
        return Response({
            'is_correct': is_correct,
            'message': 'Отлично! Решение правильное!' if is_correct else 'Попробуйте еще раз'
        })
        
    except Exercise.DoesNotExist:
        return Response(
            {'error': 'Упражнение не найдено'}, 
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {'error': str(e)}, 
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
