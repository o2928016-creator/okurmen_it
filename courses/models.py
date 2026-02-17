from django.db import models

class Teacher(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="Имя учителя")
    photo = models.ImageField(upload_to='teachers/', verbose_name="Фото учителя", null=True, blank=True)
    group_name = models.CharField(max_length=100, verbose_name="Группа (направление)", default="Backend")
    experience = models.CharField(max_length=100, verbose_name="Стаж преподавания", default="2 года")

    def __str__(self):
        return self.full_name

class Course(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название курса")
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена", default=0)
    teacher_name = models.CharField(max_length=100, verbose_name="Имя преподавателя", default="Инструктор")
    teacher_photo = models.ImageField(upload_to='teachers/', verbose_name="Фото преподавателя", null=True, blank=True)
    address = models.CharField(max_length=255, verbose_name="Адрес", default="Турусбекова 109/5")
    start_date = models.DateField(verbose_name="Дата начала", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class StudentReview(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="ФИО Студента")
    photo = models.ImageField(upload_to='students/', verbose_name="Фото студента", null=True, blank=True)
    success_story = models.CharField(max_length=255, verbose_name="Где работает / Достижение")
    review_text = models.TextField(verbose_name="Текст отзыва", blank=True)
    def __str__(self): return self.full_name

class Application(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="ФИО")
    email = models.EmailField(verbose_name="Email")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='applications')
    created_at = models.DateTimeField(auto_now_add=True)