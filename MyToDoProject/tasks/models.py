from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    STATUS_CHOICES = [
        ('منجز', 'منجز'),
        ('غير مكتمل', 'غير مكتمل'),
        ('قيد التنفيذ', 'قيد التنفيذ'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)  # كل مهمة مرتبطة بمستخدم
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='غير مكتمل')

    def __str__(self):
        return self.name