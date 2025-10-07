from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter

# إعداد API Router
router = DefaultRouter()
router.register(r'api/tasks', views.TaskViewSet, basename='api-tasks')

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.tasks_view, name='tasks'),
    path('edit/<int:task_id>/', views.edit_task, name='edit_task'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
]

# إضافة روابط API
urlpatterns += router.urls