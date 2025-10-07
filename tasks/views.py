from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q  # لإضافة البحث في أكثر من حقل
from .models import Task

# DRF imports
from rest_framework import viewsets, permissions
from .serializers import TaskSerializer


# -------------------------------
# Views التقليدية للـ HTML
# -------------------------------

def register_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']
        password_confirm = request.POST['password_confirm']

        # تحقق من تطابق كلمة المرور
        if password != password_confirm:
            error = "كلمة المرور وتأكيدها غير متطابقين"
            return render(request, 'register.html', {'error': error})

        # تحقق من وجود اسم المستخدم مسبقًا
        if User.objects.filter(username=username).exists():
            error = "اسم المستخدم موجود بالفعل"
            return render(request, 'register.html', {'error': error})

        # إنشاء المستخدم الجديد
        User.objects.create_user(username=username, password=password, email=email)
        return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('tasks')
        else:
            error = "اسم المستخدم أو كلمة المرور غير صحيحة"
            return render(request, 'login.html', {'error': error})
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def tasks_view(request):
    # 🟢 دعم البحث في الاسم والوصف
    query = request.GET.get('q')
    if query:
        tasks = Task.objects.filter(
            Q(user=request.user),
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    else:
        tasks = Task.objects.filter(user=request.user)

    # 🟢 إضافة مهمة جديدة
    if request.method == 'POST':
        name = request.POST['name']
        description = request.POST['description']
        status = request.POST['status']
        Task.objects.create(user=request.user, name=name, description=description, status=status)
        return redirect('tasks')

    return render(request, 'tasks.html', {'tasks': tasks})


@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    if request.method == 'POST':
        task.name = request.POST['name']
        task.description = request.POST['description']
        task.status = request.POST['status']
        task.save()
        return redirect('tasks')
    return render(request, 'edit_task.html', {'task': task})


@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.delete()
    return redirect('tasks')


# -------------------------------
# API Views باستخدام DRF
# -------------------------------

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # كل مستخدم يرى فقط مهامه
        return Task.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)