from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from rest_framework import generics, permissions, parsers
from .models import Course, StudentReview, Application, Teacher
from .serializers import CourseSerializer, UserSerializer, StudentReviewSerializer, ApplicationSerializer, TeacherSerializer

# --- API ДЛЯ УЧИТЕЛЕЙ ---
class TeacherListCreateView(generics.ListCreateAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    permission_classes = [permissions.AllowAny]
    parser_classes = [parsers.MultiPartParser, parsers.FormParser]

# --- СТРАНИЦЫ САЙТА ---
def index_page(request):
    courses = Course.objects.all().order_by('-created_at')
    students = StudentReview.objects.all().order_by('-id')
    teachers = Teacher.objects.all() # Добавили учителей для вывода на сайт
    return render(request, 'courses/index.html', {
        'courses': courses,
        'students': students,
        'teachers': teachers
    })

def register_page(request): return render(request, 'courses/register.html')
def profile_page(request): return render(request, 'courses/profile.html')

def course_detail_page(request, course_name):
    course = get_object_or_404(Course, name=course_name)
    return render(request, 'courses/course_detail.html', {'course': course})

# --- API ДЛЯ КУРСОВ И ОСТАЛЬНОГО ---
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

class CourseListCreateView(generics.ListCreateAPIView):
    queryset = Course.objects.all().order_by('-created_at')
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# API для студентов (List + Create с поддержкой ФОТО)
class StudentReviewListView(generics.ListCreateAPIView):
    queryset = StudentReview.objects.all()
    serializer_class = StudentReviewSerializer
    permission_classes = [permissions.AllowAny]
    parser_classes = [parsers.MultiPartParser, parsers.FormParser]

class ApplicationCreateView(generics.CreateAPIView):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.AllowAny]