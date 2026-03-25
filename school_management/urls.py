from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from core.views import landing_view, dashboard_view, settings_view, admissions_view, admissions_success_view, contact_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', landing_view, name='landing'),
    path('admissions/', admissions_view, name='admissions'),
    path('admissions/success/', admissions_success_view, name='admissions_success'),
    path('contact/', contact_view, name='contact'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('settings/', settings_view, name='settings'),
    path('students/', include('students.urls')),
    path('teachers/', include('teachers.urls')),
    path('classes/', include('classes.urls')),
    path('notices/', include('notices.urls')),
    path('attendance/', include('attendance.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/login/'), name='logout'),
]
