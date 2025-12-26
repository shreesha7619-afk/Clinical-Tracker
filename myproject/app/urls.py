from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-student/', views.add_students, name='add_student'),
    path('view-students/', views.view_students, name='view_students'),
    path('delete-student/<int:id>/', views.delete_students, name='delete_student'),
    # Patient routes (aliases for clinic theme)
    path('add-patient/', views.add_students, name='add_patient'),
    path('view-patients/', views.view_students, name='view_patients'),
    path('delete-patient/<int:id>/', views.delete_students, name='delete_patient'),
]