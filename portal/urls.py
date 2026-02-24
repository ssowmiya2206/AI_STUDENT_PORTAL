from django.urls import path
from . import views

urlpatterns = [

    # General
    path('', views.landing, name='landing'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    # Student
    path('student/dashboard/', views.student_dashboard),
    path('student/profile/', views.student_profile),
    path('student/attendance/', views.student_attendance),
    path('student/marks/', views.student_marks),
    path('student/assignment/', views.student_assignment),
    path('student/ai-analysis/', views.student_ai_analysis),
    path('student/career/', views.student_career),

    # Faculty
    path('faculty/dashboard/', views.faculty_dashboard),
    path('faculty/manage-attendance/', views.manage_attendance),
    path('faculty/upload-marks/', views.upload_marks),
    path('faculty/analytics/', views.faculty_analytics),

    # Admin (Custom)
    path('admin/dashboard/', views.admin_dashboard),
    path('admin/manage-students/', views.manage_students),
    path('admin/manage-faculty/', views.manage_faculty),
    path('admin/courses/', views.courses),
    path('admin/reports/', views.reports),

    # AI Module
    path('ai/predictive/', views.predictive_analytics),
    path('ai/visualization/', views.visualization),
    path('ai/chatbot/', views.chatbot),
]