
import jdatetime

from django.contrib import admin
from django.utils import timezone

from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "recipient",
        "notification_type",
        "is_read",
        "jalali_created_at",
    )

    list_filter = (
        "notification_type",
        "is_read",
        "created_at",
    )

    search_fields = (
        "title",
        "message",
        "recipient__first_name",
        "recipient__last_name",
        "recipient__national_id",
    )

    readonly_fields = (
        "jalali_created_at",
    )

    ordering = (
        "-created_at",
    )

    list_select_related = (
        "recipient",
    )

    @admin.display(description="تاریخ ایجاد")
    def jalali_created_at(self, obj):
        if not obj.created_at:
            return "—"

        value = timezone.localtime(obj.created_at)

        return jdatetime.datetime.fromgregorian(
            datetime=value
        ).strftime("%Y/%m/%d - %H:%M")
