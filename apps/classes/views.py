from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Class
from .forms import ClassForm

class ClassListView(LoginRequiredMixin, ListView):
    model = Class
    template_name = 'classes/list.html'
    context_object_name = 'classes'

class ClassCreateView(LoginRequiredMixin, CreateView):
    model = Class
    form_class = ClassForm
    template_name = 'classes/form.html'
    success_url = reverse_lazy('class_list')

class ClassUpdateView(LoginRequiredMixin, UpdateView):
    model = Class
    form_class = ClassForm
    template_name = 'classes/form.html'
    success_url = reverse_lazy('class_list')

class ClassDeleteView(LoginRequiredMixin, DeleteView):
    model = Class
    template_name = 'classes/delete_confirm.html'
    success_url = reverse_lazy('class_list')
