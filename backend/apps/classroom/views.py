
from django.db.models import Count
from django.db.models.deletion import ProtectedError
from django.http import Http404

from rest_framework import status
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Classroom, ClassroomEnrollment
from .permissions import IsSchoolManager
from .serializers import (
    ClassroomEnrollmentSerializer,
    ClassroomSerializer,
    ClassroomStudentSerializer,
)


def classroom_queryset():
    return Classroom.objects.annotate(
        students_count=Count("enrollments")
    )


class ClassroomListCreateView(APIView):
    authentication_classes = (SessionAuthentication,)

    def get_permissions(self):
        if self.request.method == "POST":
            return (
                IsAuthenticated(),
                IsSchoolManager(),
            )

        return (IsAuthenticated(),)

    def get(self, request):
        classrooms = classroom_queryset()

        academic_year = request.query_params.get("academic_year")
        grade = request.query_params.get("grade")
        study_field = request.query_params.get("field")

        if academic_year:
            classrooms = classrooms.filter(
                academic_year=academic_year
            )

        if grade:
            classrooms = classrooms.filter(
                grade=grade
            )

        if study_field:
            classrooms = classrooms.filter(
                field=study_field
            )

        serializer = ClassroomSerializer(
            classrooms,
            many=True,
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = ClassroomSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)
        classroom = serializer.save()

        return Response(
            ClassroomSerializer(classroom).data,
            status=status.HTTP_201_CREATED,
        )


class ClassroomDetailView(APIView):
    authentication_classes = (SessionAuthentication,)

    def get_permissions(self):
        if self.request.method in ("PATCH", "DELETE"):
            return (
                IsAuthenticated(),
                IsSchoolManager(),
            )

        return (IsAuthenticated(),)

    def get_object(self, pk):
        try:
            return classroom_queryset().get(pk=pk)

        except Classroom.DoesNotExist as exc:
            raise Http404 from exc

    def get(self, request, pk):
        classroom = self.get_object(pk)

        serializer = ClassroomSerializer(classroom)

        return Response(serializer.data)

    def patch(self, request, pk):
        classroom = self.get_object(pk)

        serializer = ClassroomSerializer(
            classroom,
            data=request.data,
            partial=True,
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        updated_classroom = classroom_queryset().get(pk=pk)

        return Response(
            ClassroomSerializer(updated_classroom).data
        )

    def delete(self, request, pk):
        classroom = self.get_object(pk)

        try:
            classroom.delete()

        except ProtectedError:
            return Response(
                {
                    "detail": "این کلاس دانش‌آموز دارد و قابل حذف نیست."
                },
                status=status.HTTP_409_CONFLICT,
            )

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )


class ClassroomStudentsView(APIView):
    authentication_classes = (SessionAuthentication,)
    permission_classes = (
        IsAuthenticated,
        IsSchoolManager,
    )

    def get_classroom(self, pk):
        try:
            return Classroom.objects.get(pk=pk)

        except Classroom.DoesNotExist as exc:
            raise Http404 from exc

    def get(self, request, pk):
        classroom = self.get_classroom(pk)

        enrollments = (
            ClassroomEnrollment.objects
            .filter(classroom=classroom)
            .select_related("student")
        )

        serializer = ClassroomStudentSerializer(
            enrollments,
            many=True,
        )

        return Response(serializer.data)

    def post(self, request, pk):
        classroom = self.get_classroom(pk)

        serializer = ClassroomEnrollmentSerializer(
            data=request.data,
            context={
                "classroom": classroom,
            },
        )

        serializer.is_valid(raise_exception=True)
        enrollment = serializer.save()

        return Response(
            ClassroomStudentSerializer(enrollment).data,
            status=status.HTTP_201_CREATED,
        )


class ClassroomStudentRemoveView(APIView):
    authentication_classes = (SessionAuthentication,)
    permission_classes = (
        IsAuthenticated,
        IsSchoolManager,
    )

    def delete(self, request, pk, student_id):
        try:
            enrollment = ClassroomEnrollment.objects.get(
                classroom_id=pk,
                student_id=student_id,
            )

        except ClassroomEnrollment.DoesNotExist as exc:
            raise Http404(
                "این دانش‌آموز عضو این کلاس نیست."
            ) from exc

        enrollment.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
