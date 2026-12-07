from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    # Django Admin
    path("admin/", admin.site.urls),

    # API
    path(
        "api/auth/",
        include("apps.accounts.urls"),
    ),
    path(
        "api/news/",
        include("apps.news.urls"),
    ),
    path(
        "api/teachers/",
        include("apps.teachers.urls"),
    ),
    path(
        "api/statistics/",
        include("apps.school_statistics.urls"),
    ),
    path(
        "api/gallery/",
        include("apps.gallery.urls"),
    ),
    path(
        "api/notifications/",
        include("apps.notifications.urls"),
    ),
    path(
        "api/school-status/",
        include("apps.school_status.urls"),
    ),
    path(
        "api/hero/",
        include("apps.hero.urls")
    ),
    path(
        "api/classrooms/",
        include("apps.classroom.urls")
    )
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )