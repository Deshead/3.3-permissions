import django_filters

from advertisements.models import Advertisement


class AdvertisementFilter(django_filters.FilterSet):
    """Фильтр для объявлений."""

    created_at = django_filters.DateFromToRangeFilter()

    class Meta:
        model = Advertisement
        fields = ("creator", "status", "created_at")
