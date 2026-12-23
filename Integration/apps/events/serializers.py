from django.utils import timezone
from rest_framework import serializers
from .models import Event


class EventSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    type = serializers.CharField(source="category", read_only=True)
    off = serializers.IntegerField(source="discount_percent", read_only=True)
    pop = serializers.IntegerField(source="popularity", read_only=True)
    final_price = serializers.SerializerMethodField()
    seats_left = serializers.IntegerField(read_only=True)
    days = serializers.IntegerField(source="duration_days", read_only=True)
    is_registration_open = serializers.BooleanField(read_only=True)
    date = serializers.SerializerMethodField()
    time = serializers.SerializerMethodField()
    deadline = serializers.SerializerMethodField()
    added = serializers.SerializerMethodField()
    img = serializers.SerializerMethodField()
    group = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = [
            "id",
            "code",
            "title",
            "slug",
            "description",
            "category",
            "type",
            "level",
            "mode",
            "venue",
            "partner",
            "start_date",
            "end_date",
            "registration_start",
            "registration_end",
            "date",
            "time",
            "deadline",
            "days",
            "status",
            "capacity",
            "seats_left",
            "is_registration_open",
            "mrp",
            "discount_percent",
            "off",
            "final_price",
            "group_size",
            "group_extra_off",
            "group",
            "rating",
            "rating_count",
            "bestseller",
            "popularity",
            "pop",
            "banner_image",
            "img",
            "external_url",
            "added",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "slug", "created_at", "updated_at"]

    def get_final_price(self, obj):
        return float(obj.final_price)

    def get_date(self, obj):
        return timezone.localtime(obj.start_date).strftime("%Y-%m-%d")

    def get_time(self, obj):
        return timezone.localtime(obj.start_date).strftime("%I:%M %p").lstrip("0")

    def get_deadline(self, obj):
        return timezone.localtime(obj.registration_end).strftime("%Y-%m-%d")

    def get_added(self, obj):
        return timezone.localtime(obj.created_at).strftime("%Y-%m-%d")

    def get_img(self, obj):
        if obj.banner_image:
            request = self.context.get("request")
            return request.build_absolute_uri(obj.banner_image.url) if request else obj.banner_image.url
        return ""

    def get_group(self, obj):
        if obj.group_size and obj.group_extra_off and obj.group_extra_off > 0:
            return {"n": obj.group_size, "extra": int(obj.group_extra_off)}
        return None
