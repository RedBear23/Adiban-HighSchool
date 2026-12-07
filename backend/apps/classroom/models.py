
import re

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models


FIELD_CHOICES = (
    ("experimental", "تجربی"),
    ("mathematics", "ریاضی"),
    ("humanities", "انسانی"),
)


def validate_academic_year(value):
    if not re.fullmatch(r"[0-9۰-۹]{4}-[0-9۰-۹]{4}", value):
        raise ValidationError(
            "سال تحصیلی باید با قالبی مانند ۱۴۰۵-۱۴۰۶ وارد شود."
        )


class Classroom(models.Model):
    name = models.CharField(
        max_length=50,
        verbose_name="نام کلاس",
    )

    grade = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1)],
        verbose_name="پایه تحصیلی",
    )

    field = models.CharField(
        max_length=20,
        choices=FIELD_CHOICES,
        verbose_name="رشته تحصیلی",
    )

    academic_year = models.CharField(
        max_length=9,
        validators=[validate_academic_year],
        verbose_name="سال تحصیلی",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="زمان ایجاد",
    )

    class Meta:
        ordering = ("academic_year", "grade", "field", "name")

        verbose_name = "کلاس"
        verbose_name_plural = "کلاس‌ها"

        constraints = [
            models.UniqueConstraint(
                fields=("name", "grade", "field", "academic_year"),
                name="uniq_classroom_identity",
            ),
        ]

    def __str__(self):
        return (
            f"{self.grade} {self.get_field_display()} - "
            f"{self.name} ({self.academic_year})"
        )


class ClassroomEnrollment(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="classroom_enrollments",
        limit_choices_to={"role": "student"},
        verbose_name="دانش‌آموز",
    )

    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.PROTECT,
        related_name="enrollments",
        verbose_name="کلاس",
    )

    enrolled_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="زمان عضویت",
    )

    class Meta:
        ordering = ("-enrolled_at",)

        verbose_name = "عضویت دانش‌آموز"
        verbose_name_plural = "عضویت دانش‌آموزان"

        constraints = [
            models.UniqueConstraint(
                fields=("student",),
                name="uniq_classroom_student",
            ),
        ]

    def clean(self):
        super().clean()

        if (
            self.student_id
            and getattr(self.student, "role", None) != "student"
        ):
            raise ValidationError({
                "student": "فقط کاربران با نقش دانش‌آموز می‌توانند عضو کلاس شوند."
            })

    def __str__(self):
        return f"{self.student} - {self.classroom}"
