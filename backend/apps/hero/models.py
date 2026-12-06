
from django.db import models


class HeroSlide(models.Model):
    image = models.ImageField(
        upload_to="hero/slides/",
        verbose_name="تصویر اسلاید",
    )

    title = models.CharField(
        max_length=200,
        verbose_name="عنوان",
    )

    description = models.TextField(
        verbose_name="توضیحات",
    )

    primary_action_label = models.CharField(
        max_length=100,
        verbose_name="متن دکمه اصلی",
    )

    primary_action_href = models.CharField(
        max_length=500,
        verbose_name="لینک دکمه اصلی",
    )

    secondary_action_label = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="متن دکمه دوم",
    )

    secondary_action_href = models.CharField(
        max_length=500,
        blank=True,
        verbose_name="لینک دکمه دوم",
    )

    order = models.PositiveIntegerField(
        default=0,
        verbose_name="ترتیب نمایش",
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال",
    )

    class Meta:
        ordering = ("order", "id")
        verbose_name = "اسلاید هیرو"
        verbose_name_plural = "اسلایدهای هیرو"

    def __str__(self):
        return self.title
