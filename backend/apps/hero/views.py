from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny

from .models import HeroSlide
from .serializers import HeroSlideSerializer


class HeroSlideListAPIView(ListAPIView):
    queryset = HeroSlide.objects.filter(is_active=True)
    serializer_class = HeroSlideSerializer
    permission_classes = [AllowAny]
    pagination_class = None
