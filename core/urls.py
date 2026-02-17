"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from courses import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # --- 1. ТВОЙ САЙТ (Фронтенд) ---
    path('', views.index_page, name='home'),
    path('join/', views.register_page, name='join_page'),
    path('profile/', views.profile_page, name='profile'),
    path('course/<str:course_name>/', views.course_detail_page, name='course_detail'),

    # --- 2. АДМИНКА ---
    path('admin/', admin.site.urls),

    # --- 3. API (Все эндпоинты) ---
    path('api/register/', views.RegisterView.as_view(), name='register'),
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/courses/', views.CourseListCreateView.as_view(), name='course-list'),
    path('api/courses/<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),

    # Теперь будут работать оба варианта: и reviews, и students
    path('api/reviews/', views.StudentReviewListView.as_view(), name='reviews'),
    path('api/students/', views.StudentReviewListView.as_view(), name='student-list'),

    path('api/applications/', views.ApplicationCreateView.as_view(), name='apply'),

    # --- 4. API ДЛЯ УЧИТЕЛЕЙ ---
    path('api/teachers/', views.TeacherListCreateView.as_view(), name='teacher-list'),
]

# МАГИЯ ДЛЯ ОТОБРАЖЕНИЯ ФОТО
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)