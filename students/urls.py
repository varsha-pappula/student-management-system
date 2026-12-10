from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add-student/', views.add_student, name='add_student'),
    path('students/', views.view_students, name='view_students'),
    path('edit-student/<int:id>/', views.edit_student, name='edit_student'),
    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),
    path('courses/', views.manage_courses, name='manage_courses'),
    path('edit-course/<int:id>/', views.edit_course, name='edit_course'),
    path('delete-course/<int:id>/', views.delete_course, name='delete_course'),  
    path('student-details/<int:id>/', views.student_details, name='student_details'),
    path('export-students/', views.export_students, name='export_students'),
    path('attendance/', views.attendance, name='attendance'),
    path('attendance-report/', views.attendance_report, name='attendance_report'),
    path(
    'student-monthly-report/',
    views.student_monthly_report,
    name='student_monthly_report'
    ),
]