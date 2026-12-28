from django.db.models import Q
from django.shortcuts import render,redirect,get_object_or_404
from django.views import View
from .models import Student, Subject, Teacher
from .forms import TeacherForm, SubjectForm, StudentForm

class HomeView(View):
    def get(self, request):
        return render(request,
        'home.html'
        )
class StudentView(View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            students = Student.objects.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search)
            )
        else:
            students = Student.objects.all()
        return render(
            request,
            'student/student.html',
            {
                'students': students,
                'search': search,
            }
        )
class CreateStudentView(View):
    def get(self, request):
        form = StudentForm()
        return render(
            request,
            'student/create_student.html',
            {'form': form}
        )

    def post(self, request):
        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('students')

        return render(
            request,
            'student/create_student.html',
            {'form': form}
        )
class DetailStudentView(View):
    def get(self, request, pk):
        student = Student.objects.get(pk=pk)
        return render(
            request,
            'student/detail_student.html',
            {
                'student': student,
            }
        )
class DeleteStudentView(View):
    def get(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        return render(
            request,
            'student/delete_student.html',
            {'student': student}
        )

    def post(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        student.delete()
        return redirect('students')

class SubjectView(View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            subjects = Subject.objects.filter(
                Q(subject__icontains=search)
            )
        else:
            subjects = Subject.objects.all()
        return render(
            request,
            'subject/subject.html',
            {
                'subjects': subjects,
                'search': search,
            }
        )
class DetailSubjectView(View):
    def get(self, request, pk):
        subject = Subject.objects.get(pk=pk)
        return render(
            request,
            'subject/detail_subject.html',
            {
                'subject': subject,
            }
        )
class CreateSubjectView(View):
    def get(self, request):
        form = SubjectForm()
        return render(
            request,
            'subject/create_subject.html',
            {'form': form}
        )

    def post(self, request):
        form = SubjectForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('subjects')

        return render(
            request,
            'subject/create_subject.html',
            {'form': form}
        )
class DeleteSubjectView(View):
    def get(self, request, pk):
        subject = get_object_or_404(Subject, pk=pk)
        return render(
            request,
            'subject/delete_teacher.html',
            {'subject': subject}
        )

    def post(self, request, pk):
        subject = get_object_or_404(Subject, pk=pk)
        subject.delete()
        return redirect('subjects')

class TeacherView(View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            teachers = Teacher.objects.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search)
            )
        else:
            teachers = Teacher.objects.all()
        return render(
            request,
            'teacher/teacher.html',
            {
                'teachers': teachers,
                'search': search,
            }
        )
class DetailTeacherView(View):
    def get(self, request, pk):
        teacher = Teacher.objects.get(pk=pk)
        return render(
            request,
            'teacher/detail_teacher.html',
            {
                'teacher': teacher,
            }
        )
class CreateTeacherView(View):
    def get(self, request):
        form = TeacherForm()
        return render(
            request,
            'teacher/create_teacher.html',
            {'form': form}
        )

    def post(self, request):
        form = TeacherForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('teachers')

        return render(
            request,
            'teacher/create_teacher.html',
            {'form': form}
        )
class DeleteTeacherView(View):
    def get(self, request, pk):
        teacher = get_object_or_404(Teacher, pk=pk)
        return render(
            request,
            'teacher/delete_teacher.html',
            {'teacher': teacher}
        )

    def post(self, request, pk):
        teacher = get_object_or_404(Teacher, pk=pk)
        teacher.delete()
        return redirect('teachers')