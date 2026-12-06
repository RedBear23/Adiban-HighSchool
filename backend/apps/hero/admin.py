
from django.contrib import admin

from .models import HeroSlide


@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "is_active",
        "order",
        "primary_action_label",
        "secondary_action_label",
    )

    list_editable = (
        "is_active",
        "order",
    )

    list_filter = ("is_active",)

    search_fields = (
        "title",
        "description",
    )

    ordering = ("order", "id")

    fieldsets = (
        (
            "محتوای اسلاید",
            {
                "fields": (
                    "image",
                    "title",
                    "description",
                ),
            },
        ),
        (
            "دکمه اصلی",
            {
                "fields": (
                    "primary_action_label",
                    "primary_action_href",
                ),
            },
        ),
        (
            "دکمه دوم",
            {
                "fields": (
                    "secondary_action_label",
                    "secondary_action_href",
                ),
            },
        ),
        (
            "تنظیمات نمایش",
            {
                "fields": (
                    "is_active",
                    "order",
                ),
            },
        ),
    )
