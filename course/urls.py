from django.urls import path
from .views import (
    HomeView,
    StudentView, DetailStudentView, CreateStudentView,
    SubjectView, DetailSubjectView, CreateSubjectView,
    TeacherView, DetailTeacherView, CreateTeacherView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('student/', StudentView.as_view(), name='students'),
    path('student/<int:pk>', DetailStudentView.as_view(), name='detail_student'),
    path('student/create/', CreateStudentView.as_view(), name='create_student'),
    path('subject/', SubjectView.as_view(), name='subjects'),
    path('subject/<int:pk>/', DetailSubjectView.as_view(), name='detail_subject'),
    path('subject/create/', CreateSubjectView.as_view(), name='create_subject'),
    path('teacher/', TeacherView.as_view(), name='teachers'),
    path('teacher/<int:pk>/', DetailTeacherView.as_view(), name='detail_teacher'),
    path('teacher/create/', CreateTeacherView.as_view(), name='create_teacher'),
]
