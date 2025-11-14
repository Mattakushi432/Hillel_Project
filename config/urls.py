from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from courses import template_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('courses.urls')),
    
    # Authentication
    path('accounts/', include('allauth.urls')),
    path('accounts/', include('accounts.urls')),
    
    # HTML страницы
    path('', template_views.home, name='home'),
    path('languages/', template_views.languages_list, name='languages'),
    path('languages/<slug:slug>/', template_views.language_detail, name='language_detail'),
    path('courses/', template_views.courses_list, name='courses'),
    path('courses/<slug:slug>/', template_views.course_detail, name='course_detail'),
    path('lessons/<slug:slug>/', template_views.lesson_detail, name='lesson_detail'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
