from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.StudentLoginView.as_view(), name='login'),
    path('logout/', views.StudentLogoutView.as_view(), name='logout'),
    path('register/', views.StudentRegistrationView.as_view(), name='register'),
]
