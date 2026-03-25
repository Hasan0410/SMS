from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from students.admission_form import AdmissionForm


def landing_view(request):
    return render(request, 'landing/index.html')


def admissions_view(request):
    if request.method == 'POST':
        form = AdmissionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admissions_success')
    else:
        form = AdmissionForm()
    return render(request, 'landing/admissions.html', {'form': form})


def admissions_success_view(request):
    return render(request, 'landing/admissions_success.html')


def contact_view(request):
    return render(request, 'landing/contact.html')


@login_required
def dashboard_view(request):
    user = request.user

    # Role-based routing
    if hasattr(user, 'role'):
        if user.role == 'teacher':
            from notices.models import Notice
            from attendance.models import Attendance
            from classes.models import Class
            import datetime
            today = datetime.date.today()
            my_classes = Class.objects.all()  # Teachers can view all classes
            recent_notices = Notice.objects.filter(is_active=True).order_by('-created_at')[:5]
            today_attendance = Attendance.objects.filter(date=today).count()
            return render(request, 'dashboard/teacher.html', {
                'my_classes': my_classes,
                'recent_notices': recent_notices,
                'today_attendance': today_attendance,
                'today': today,
            })

        elif user.role == 'student':
            from notices.models import Notice
            from attendance.models import Attendance
            from students.models import Student
            recent_notices = Notice.objects.filter(is_active=True).order_by('-created_at')[:5]
            try:
                student_obj = Student.objects.get(email=user.email)
                attendance_records = Attendance.objects.filter(student=student_obj).order_by('-date')[:10]
                present_count = attendance_records.filter(status='present').count()
                absent_count = attendance_records.filter(status='absent').count()
            except Student.DoesNotExist:
                student_obj = None
                attendance_records = []
                present_count = absent_count = 0
            return render(request, 'dashboard/student.html', {
                'student_obj': student_obj,
                'recent_notices': recent_notices,
                'attendance_records': attendance_records,
                'present_count': present_count,
                'absent_count': absent_count,
            })

    # Admin dashboard — real stats
    from students.models import Student
    from teachers.models import Teacher
    from classes.models import Class
    from notices.models import Notice
    from attendance.models import Attendance
    import datetime

    context = {
        'student_count':   Student.objects.count(),
        'teacher_count':   Teacher.objects.count(),
        'class_count':     Class.objects.count(),
        'notice_count':    Notice.objects.filter(is_active=True).count(),
        'recent_students': Student.objects.select_related('class_assigned').order_by('-created_at')[:5],
        'recent_notices':  Notice.objects.filter(is_active=True).order_by('-created_at')[:5],
        'today_attendance': Attendance.objects.filter(date=datetime.date.today()).count(),
    }
    return render(request, 'dashboard/index.html', context)


def is_admin(user):
    return user.is_staff or (hasattr(user, 'role') and user.role == 'admin')


@login_required
@user_passes_test(is_admin)
def settings_view(request):
    if request.method == 'POST':
        from django.contrib import messages
        messages.success(request, 'Settings updated successfully!')
    return render(request, 'dashboard/settings.html')
