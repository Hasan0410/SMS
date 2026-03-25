from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.utils import timezone
from students.models import Student
from classes.models import Class
from .models import Attendance
from .forms import AttendanceFilterForm


class AttendanceListView(LoginRequiredMixin, View):
    """Show attendance records, filterable by class and date."""

    def get(self, request):
        form = AttendanceFilterForm(request.GET or None)
        records = Attendance.objects.select_related('student', 'class_ref').all()

        if form.is_valid():
            records = records.filter(
                class_ref=form.cleaned_data['class_ref'],
                date=form.cleaned_data['date'],
            )

        return render(request, 'attendance/list.html', {
            'form': form,
            'records': records,
        })


class AttendanceTakeView(LoginRequiredMixin, View):
    """Bulk-mark attendance for a whole class on a specific date."""

    def get(self, request):
        class_id = request.GET.get('class_id')
        date_str = request.GET.get('date', str(timezone.localdate()))
        selected_class = None
        students = []

        if class_id:
            try:
                selected_class = Class.objects.get(pk=class_id)
                students = Student.objects.filter(class_assigned=selected_class)
                # Pre-load existing records for that date
                existing = {
                    a.student_id: a.status
                    for a in Attendance.objects.filter(
                        class_ref=selected_class, date=date_str
                    )
                }
                for s in students:
                    s.current_status = existing.get(s.pk, 'present')
            except Class.DoesNotExist:
                pass

        classes = Class.objects.all()
        return render(request, 'attendance/take.html', {
            'classes': classes,
            'selected_class': selected_class,
            'students': students,
            'date': date_str,
        })

    def post(self, request):
        class_id = request.POST.get('class_id')
        date_str = request.POST.get('date')

        try:
            selected_class = Class.objects.get(pk=class_id)
        except Class.DoesNotExist:
            return redirect('attendance_take')

        students = Student.objects.filter(class_assigned=selected_class)
        for student in students:
            status = request.POST.get(f'status_{student.pk}', 'absent')
            Attendance.objects.update_or_create(
                student=student,
                date=date_str,
                defaults={'class_ref': selected_class, 'status': status},
            )

        return redirect(f'/attendance/?class_ref={class_id}&date={date_str}')
