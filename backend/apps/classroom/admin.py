
import jdatetime

from django.contrib import admin
from django.db.models import Count
from django.utils import timezone

from .models import Classroom, ClassroomEnrollment


class ClassroomEnrollmentInline(admin.TabularInline):
    model = ClassroomEnrollment

    extra = 0

    fields = (
        "student",
        "jalali_enrolled_at",
    )

    readonly_fields = (
        "student",
        "jalali_enrolled_at",
    )

    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.display(description="تاریخ ثبت‌نام")
    def jalali_enrolled_at(self, obj):
        if not obj.enrolled_at:
            return "—"

        value = timezone.localtime(obj.enrolled_at)

        return jdatetime.datetime.fromgregorian(
            datetime=value
        ).strftime("%Y/%m/%d - %H:%M")


@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "grade",
        "field_display",
        "academic_year",
        "students_count",
        "jalali_created_at",
    )

    list_filter = (
        "academic_year",
        "grade",
        "field",
    )

    search_fields = (
        "name",
        "academic_year",
    )

    ordering = (
        "-academic_year",
        "grade",
        "field",
        "name",
    )

    inlines = (
        ClassroomEnrollmentInline,
    )

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            students_total=Count("enrollments")
        )

    @admin.display(description="رشته تحصیلی")
    def field_display(self, obj):
        return obj.get_field_display()

    @admin.display(description="تعداد دانش‌آموزان")
    def students_count(self, obj):
        return obj.students_total

    @admin.display(description="تاریخ ایجاد")
    def jalali_created_at(self, obj):
        if not obj.created_at:
            return "—"

        value = timezone.localtime(obj.created_at)

        return jdatetime.datetime.fromgregorian(
            datetime=value
        ).strftime("%Y/%m/%d - %H:%M")


@admin.register(ClassroomEnrollment)
class ClassroomEnrollmentAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "classroom",
        "jalali_enrolled_at",
    )

    list_filter = (
        "classroom__academic_year",
        "classroom__grade",
        "classroom__field",
    )

    search_fields = (
        "student__first_name",
        "student__last_name",
        "student__national_id",
        "classroom__name",
    )

    list_select_related = (
        "student",
        "classroom",
    )

    readonly_fields = (
        "jalali_enrolled_at",
    )

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "student":
            kwargs["queryset"] = db_field.remote_field.model.objects.filter(
                role="student"
            )

        return super().formfield_for_foreignkey(
            db_field,
            request,
            **kwargs,
        )

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.display(description="تاریخ ثبت‌نام")
    def jalali_enrolled_at(self, obj):
        if not obj.enrolled_at:
            return "—"

        value = timezone.localtime(obj.enrolled_at)

        return jdatetime.datetime.fromgregorian(
            datetime=value
        ).strftime("%Y/%m/%d - %H:%M")
