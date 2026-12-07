from django.urls import path

from .views import (
    ClassroomDetailView,
    ClassroomListCreateView,
    ClassroomStudentRemoveView,
    ClassroomStudentsView,
)


urlpatterns = [
    path(
        "",
        ClassroomListCreateView.as_view(),
        name="classroom-list-create",
    ),

    path(
        "<int:pk>/",
        ClassroomDetailView.as_view(),
        name="classroom-detail",
    ),

    path(
        "<int:pk>/students/",
        ClassroomStudentsView.as_view(),
        name="classroom-students",
    ),

    path(
        "<int:pk>/students/<int:student_id>/",
        ClassroomStudentRemoveView.as_view(),
        name="classroom-student-remove",
    ),
]