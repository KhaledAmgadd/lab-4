from django.shortcuts import render
from .forms import StudentForm

def register_student(request):
    student = None
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
    else:
        form = StudentForm()
    return render(request, 'register_student.html', {'form': form, 'student': student})
