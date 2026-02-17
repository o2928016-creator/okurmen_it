from django.contrib import admin
from django.urls import path
from courses import views  # Импортируем весь файл views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),

    # --- СТРАНИЦЫ ---
    path('', views.index_page, name='home'),
    path('register/', views.register_page, name='register_page'),
    path('profile/', views.profile_page, name='profile'),
    path('course/<str:course_name>/', views.course_detail_page, name='course_detail'),

    # --- API (Твой старый код + новые API) ---
    path('api/register/', views.RegisterView.as_view(), name='register_api'),
    path('api/login/', TokenObtainPairView.as_view(), name='login'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/courses/', views.CourseListCreateView.as_view(), name='course-list'),
    path('api/courses/<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),

    # --- НОВЫЕ ПУТИ (СТУДЕНТЫ И УЧИТЕЛЯ) ---
    path('api/teachers/', views.TeacherListCreateView.as_view(), name='teacher-list'),
    path('api/students/', views.StudentReviewListView.as_view(), name='student-list'), # Вот путь для студентов
    path('api/apply/', views.ApplicationCreateView.as_view(), name='apply-api'),
]