from django.urls import path
from .views import HeroSlideListAPIView


urlpatterns = [
    path("", HeroSlideListAPIView.as_view(), name="hero-slides"),
]
