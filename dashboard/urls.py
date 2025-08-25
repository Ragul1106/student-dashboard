from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('attendance/', views.attendance_view, name='attendance'),
    path('grades/', views.grades_view, name='grades'),
]
