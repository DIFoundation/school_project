from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Student
from .forms import StudentForm

# READ (List)
class StudentListView(ListView):
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'

# CREATE
class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')

# UPDATE
class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')

# DELETE
class StudentDeleteView(DeleteView):
    model = Student
    success_url = reverse_lazy('student_list')

class StudentCreateView(CreateView):
    model = Student
    fields = ['first_name', 'last_name', 'email', 'enrollment_date', 'gpa'] # List specific fields
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')
