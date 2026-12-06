
from rest_framework import serializers

from .models import HeroSlide


class HeroSlideSerializer(serializers.ModelSerializer):
    primary_actions = serializers.SerializerMethodField()
    secondary_action = serializers.SerializerMethodField()

    class Meta:
        model = HeroSlide
        fields = (
            "id",
            "image",
            "title",
            "description",
            "primary_actions",
            "secondary_action",
            "order",
        )
        read_only_fields = fields

    def get_primary_actions(self, obj):
        return {
            "label": obj.primary_action_label,
            "href": obj.primary_action_href,
        }

    def get_secondary_action(self, obj):
        return {
            "label": obj.secondary_action_label,
            "href": obj.secondary_action_href,
        }
