from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages


# ===============================
# GENERAL PAGES
# ===============================

def landing(request):
    return render(request, 'portal/landing.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # Role-based redirect
            if user.is_superuser:
                return redirect('/admin/dashboard/')
            else:
                return redirect('/student/dashboard/')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'portal/login.html')


def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        else:
            User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, "Registration successful. Please login.")
            return redirect('/login/')

    return render(request, 'portal/register.html')


def logout_view(request):
    logout(request)
    return redirect('/')


# ===============================
# STUDENT PAGES
# ===============================

def student_dashboard(request):
    return render(request, 'portal/student/dashboard.html')


def student_profile(request):
    return render(request, 'portal/student/profile.html')


def student_attendance(request):
    return render(request, 'portal/student/attendance.html')


def student_marks(request):
    return render(request, 'portal/student/marks.html')


def student_assignment(request):
    return render(request, 'portal/student/assignment.html')


def student_ai_analysis(request):
    return render(request, 'portal/student/ai_analysis.html')


def student_career(request):
    return render(request, 'portal/student/career.html')


# ===============================
# FACULTY PAGES
# ===============================

def faculty_dashboard(request):
    return render(request, 'portal/faculty/dashboard.html')


def manage_attendance(request):
    return render(request, 'portal/faculty/manage_attendance.html')


def upload_marks(request):
    return render(request, 'portal/faculty/upload_marks.html')


def faculty_analytics(request):
    return render(request, 'portal/faculty/analytics.html')


# ===============================
# ADMIN PAGES (CUSTOM)
# ===============================

def admin_dashboard(request):
    return render(request, 'portal/admin/dashboard.html')


def manage_students(request):
    return render(request, 'portal/admin/manage_students.html')


def manage_faculty(request):
    return render(request, 'portal/admin/manage_faculty.html')


def courses(request):
    return render(request, 'portal/admin/courses.html')


def reports(request):
    return render(request, 'portal/admin/reports.html')


# ===============================
# AI MODULE
# ===============================

def predictive_analytics(request):
    return render(request, 'portal/ai/predictive.html')


def visualization(request):
    return render(request, 'portal/ai/visualization.html')


def chatbot(request):
    return render(request, 'portal/ai/chatbot.html')