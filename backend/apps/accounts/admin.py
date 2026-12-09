
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

import jdatetime

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    model = User

    list_display = (
        "national_id",
        "first_name",
        "last_name",
        "phone_number",
        "role",
        "is_active",
        "is_staff",
    )

    list_filter = (
        "role",
        "is_active",
        "is_staff",
        "is_superuser",
    )

    search_fields = (
        "national_id",
        "first_name",
        "last_name",
        "phone_number",
    )

    ordering = ("-date_joined",)

    readonly_fields = (
        "last_login_jalali",
        "date_joined_jalali",
    )

    fieldsets = (
        (
            None,
            {
                "fields": (
                    "national_id",
                    "password",
                )
            },
        ),
        (
            "اطلاعات شخصی",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "phone_number",
                    "profile_picture",
                )
            },
        ),
        (
            "نقش",
            {
                "fields": (
                    "role",
                )
            },
        ),
        (
            "دسترسی‌ها",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        (
            "تاریخ‌ها",
            {
                "fields": (
                    "last_login_jalali",
                    "date_joined_jalali",
                )
            },
        ),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "national_id",
                    "password1",
                    "password2",
                    "first_name",
                    "last_name",
                    "phone_number",
                    "role",
                    "is_active",
                    "is_staff",
                    "is_superuser",
                ),
            },
        ),
    )

    @admin.display(description="آخرین ورود")
    def last_login_jalali(self, obj):
        if not obj.last_login:
            return "—"

        return jdatetime.datetime.fromgregorian(
            datetime=obj.last_login
        ).strftime("%Y/%m/%d - %H:%M")

    @admin.display(description="تاریخ عضویت")
    def date_joined_jalali(self, obj):
        if not obj.date_joined:
            return "—"

        return jdatetime.datetime.fromgregorian(
            datetime=obj.date_joined
        ).strftime("%Y/%m/%d - %H:%M")
