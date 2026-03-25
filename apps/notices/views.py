from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Notice
from .forms import NoticeForm

class NoticeListView(LoginRequiredMixin, ListView):
    model = Notice
    template_name = 'notices/list.html'
    context_object_name = 'notices'
    ordering = ['-created_at']

class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff or self.request.user.role == 'admin'

class NoticeCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Notice
    form_class = NoticeForm
    template_name = 'notices/form.html'
    success_url = reverse_lazy('notice_list')
    
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class NoticeUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = Notice
    form_class = NoticeForm
    template_name = 'notices/form.html'
    success_url = reverse_lazy('notice_list')

class NoticeDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = Notice
    template_name = 'notices/delete_confirm.html'
    success_url = reverse_lazy('notice_list')
