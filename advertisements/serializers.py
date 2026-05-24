from django.contrib.auth.models import User
from rest_framework import serializers

from advertisements.models import Advertisement, AdvertisementStatusChoices


class UserSerializer(serializers.ModelSerializer):
    """Serializer для пользователя."""

    class Meta:
        model = User
        fields = ("id", "username", "first_name", "last_name")


class AdvertisementSerializer(serializers.ModelSerializer):
    """Serializer для объявления."""

    creator = UserSerializer(read_only=True)

    class Meta:
        model = Advertisement
        fields = ("id", "title", "description", "creator", "status", "created_at")

    def create(self, validated_data):
        """Проставляет текущего пользователя создателем объявления."""
        validated_data["creator"] = self.context["request"].user
        return super().create(validated_data)

    def validate(self, data):
        """Проверяет лимит открытых объявлений у пользователя."""
        request = self.context.get("request")
        user = getattr(request, "user", None)

        creator = self.instance.creator if self.instance else user
        status = data.get(
            "status",
            getattr(self.instance, "status", AdvertisementStatusChoices.OPEN),
        )

        if status == AdvertisementStatusChoices.OPEN:
            open_advertisements = Advertisement.objects.filter(
                creator=creator,
                status=AdvertisementStatusChoices.OPEN,
            )

            if self.instance:
                open_advertisements = open_advertisements.exclude(pk=self.instance.pk)

            if open_advertisements.count() >= 10:
                raise serializers.ValidationError(
                    "У пользователя не может быть больше 10 открытых объявлений."
                )

        return data
