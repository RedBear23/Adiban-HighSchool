
import jdatetime

from django.contrib import admin
from django.utils import timezone

from .models import News


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "jalali_date",
        "time",
    )

    search_fields = (
        "title",
        "descriptions",
        "author__first_name",
        "author__last_name",
        "author__national_id",
    )

    list_filter = (
        "date",
        "author__role",
    )

    readonly_fields = (
        "jalali_date",
        "time",
    )

    prepopulated_fields = {
        "slug": ("title",),
    }

    autocomplete_fields = (
        "author",
    )

    ordering = (
        "-date",
        "-time",
    )

    @admin.display(description="تاریخ")
    def jalali_date(self, obj):
        if not obj.date:
            return "—"

        return jdatetime.date.fromgregorian(
            date=obj.date
        ).strftime("%Y/%m/%d")
