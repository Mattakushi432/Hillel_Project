"""
URL configuration for DjangoProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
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

