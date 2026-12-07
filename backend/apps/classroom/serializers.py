
from django.contrib.auth import get_user_model
from django.utils import timezone

from persiantools.jdatetime import JalaliDateTime
from rest_framework import serializers

from .models import Classroom, ClassroomEnrollment


User = get_user_model()


def to_jalali_datetime(value):
    if value is None:
        return None

    value = timezone.localtime(value)

    return JalaliDateTime(value).strftime(
        "%Y/%m/%d %H:%M",
        locale="fa",
    )


class ClassroomSerializer(serializers.ModelSerializer):
    field_display = serializers.CharField(
        source="get_field_display",
        read_only=True,
    )

    created_at = serializers.SerializerMethodField()

    students_count = serializers.SerializerMethodField()

    class Meta:
        model = Classroom

        fields = (
            "id",
            "name",
            "grade",
            "field",
            "field_display",
            "academic_year",
            "created_at",
            "students_count",
        )

        read_only_fields = (
            "id",
            "created_at",
            "students_count",
            "field_display",
        )

    def get_created_at(self, obj):
        return to_jalali_datetime(obj.created_at)

    def get_students_count(self, obj):
        if hasattr(obj, "students_count"):
            return obj.students_count

        return obj.enrollments.count()

    def validate(self, attrs):
        name = attrs.get(
            "name",
            getattr(self.instance, "name", None),
        )

        grade = attrs.get(
            "grade",
            getattr(self.instance, "grade", None),
        )

        study_field = attrs.get(
            "field",
            getattr(self.instance, "field", None),
        )

        academic_year = attrs.get(
            "academic_year",
            getattr(self.instance, "academic_year", None),
        )

        duplicate = Classroom.objects.filter(
            name=name,
            grade=grade,
            field=study_field,
            academic_year=academic_year,
        )

        if self.instance:
            duplicate = duplicate.exclude(pk=self.instance.pk)

        if duplicate.exists():
            raise serializers.ValidationError(
                "کلاسی با همین نام، پایه، رشته و سال تحصیلی قبلاً ثبت شده است."
            )

        return attrs


class StudentSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = User

        fields = (
            "id",
            "first_name",
            "last_name",
            "profile_picture",
        )

        read_only_fields = fields


class ClassroomStudentSerializer(serializers.ModelSerializer):
    student = StudentSummarySerializer(read_only=True)

    enrolled_at = serializers.SerializerMethodField()

    class Meta:
        model = ClassroomEnrollment

        fields = (
            "id",
            "student",
            "enrolled_at",
        )

        read_only_fields = fields

    def get_enrolled_at(self, obj):
        return to_jalali_datetime(obj.enrolled_at)


class ClassroomEnrollmentSerializer(serializers.ModelSerializer):
    student = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role="student"),
    )

    enrolled_at = serializers.SerializerMethodField()

    class Meta:
        model = ClassroomEnrollment

        fields = (
            "id",
            "student",
            "classroom",
            "enrolled_at",
        )

        read_only_fields = (
            "id",
            "classroom",
            "enrolled_at",
        )

    def validate_student(self, student):
        if ClassroomEnrollment.objects.filter(
            student=student
        ).exists():
            raise serializers.ValidationError(
                "این دانش‌آموز قبلاً در یک کلاس ثبت‌نام شده است."
            )

        return student

    def get_enrolled_at(self, obj):
        return to_jalali_datetime(obj.enrolled_at)

    def create(self, validated_data):
        classroom = self.context["classroom"]

        return ClassroomEnrollment.objects.create(
            classroom=classroom,
            **validated_data,
        )
