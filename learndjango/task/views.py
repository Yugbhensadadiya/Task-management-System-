from django.shortcuts import render
from django.views import View
from .models import Task
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
# Create your views here.

class TaskListView(LoginRequiredMixin,ListView):
    model=Task
    template_name='dashboard.html'
    context_object_name='tasks'

    def get_queryset(self):
        tasks=Task.objects.filter(user=self.request.user)

        search=self.request.GET.get('search')

        if search:
            tasks=tasks.filter(title__icontains=search)
        return tasks

        

class TaskCreateView(LoginRequiredMixin, CreateView):
    model=Task
    fields=['title','description']
    template_name='task.html'
    success_url=reverse_lazy('dashboard')

    def form_valid(self, form):
        form.instance.user = self.request.user   
        return super().form_valid(form)
    
class DeleteTaskView(LoginRequiredMixin, DeleteView):
    model=Task
    success_url=reverse_lazy('dashboard')

    def get_queryset(self):
        tasks=Task.objects.filter(user=self.request.user)
        return tasks
    
class UpdateView(LoginRequiredMixin,UpdateView):
    model=Task
    fields=['title','description']
    template_name='update.html'
    success_url=reverse_lazy('dashboard')

    def get_queryset(self):
        tasks=Task.objects.filter(user=self.request.user)
        return tasks