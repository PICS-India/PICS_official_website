from decimal import Decimal, ROUND_HALF_UP
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class Event(models.Model):
    PROGRAM_TYPE_CHOICES = [
        ("Webinar", "Webinar"),
        ("Workshop", "Workshop"),
        ("Bootcamp", "Bootcamp"),
        ("Dialogue", "Dialogue"),
        ("Cohort", "Cohort"),
    ]

    MODE_CHOICES = [
        ("Online", "Online"),
        ("Offline", "Offline"),
        ("Hybrid", "Hybrid"),
    ]

    STATUS_CHOICES = [
        ("upcoming", "Upcoming"),
        ("ongoing", "Ongoing"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    code = models.SlugField(max_length=50, unique=True, blank=True, help_text="Short identifier used by the frontend (e.g. delim).")
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=40, choices=PROGRAM_TYPE_CHOICES, default="Bootcamp")
    level = models.CharField(max_length=60, default="Beginner")
    mode = models.CharField(max_length=20, choices=MODE_CHOICES, default="Online")
    venue = models.CharField(max_length=255, blank=True)
    partner = models.CharField(max_length=120, blank=True, help_text="Optional co-host label (e.g. With HerHype.in).")

    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    registration_start = models.DateTimeField()
    registration_end = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="upcoming")

    capacity = models.PositiveIntegerField(default=100)
    mrp = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"), validators=[MinValueValidator(0)])
    discount_percent = models.PositiveSmallIntegerField(default=0, validators=[MaxValueValidator(100)])
    group_size = models.PositiveSmallIntegerField(null=True, blank=True)
    group_extra_off = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"), validators=[MinValueValidator(0)])

    rating = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
    )
    rating_count = models.PositiveIntegerField(default=0)
    bestseller = models.BooleanField(default=False)
    popularity = models.PositiveIntegerField(default=0)

    banner_image = models.ImageField(upload_to="events/banners/", blank=True, null=True)
    external_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def final_price(self):
        factor = Decimal(100 - self.discount_percent) / Decimal(100)
        return (self.mrp * factor).quantize(Decimal("1"), rounding=ROUND_HALF_UP)

    @property
    def duration_days(self):
        delta = (self.end_date.date() - self.start_date.date()).days
        return max(1, delta + 1 if delta == 0 else delta)

    @property
    def seats_taken(self):
        if not self.pk:
            return 0
        total = (
            self.registrations.exclude(status="cancelled")
            .aggregate(total=models.Sum("seats"))
            .get("total")
        )
        return total or 0

    @property
    def seats_left(self):
        return max(0, self.capacity - self.seats_taken)

    @property
    def is_registration_open(self):
        now = timezone.now()
        return (
            self.status in {"upcoming", "ongoing"}
            and self.registration_start <= now <= self.registration_end
            and self.seats_left > 0
        )

    def clean(self):
        errors = {}
        if self.start_date and self.end_date and self.end_date < self.start_date:
            errors["end_date"] = "End date cannot be before start date."
        if self.registration_start and self.registration_end and self.registration_end < self.registration_start:
            errors["registration_end"] = "Registration deadline cannot be before registration start."
        if self.group_size is not None and self.group_size < 2:
            errors["group_size"] = "Group size must be at least 2."
        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)[:220] or "event"
            slug = base_slug
            counter = 1
            while Event.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        if not self.code:
            self.code = self.slug[:50]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        db_table = "pics_events"
        ordering = ["-popularity", "start_date"]
        verbose_name = "Event"
        verbose_name_plural = "Events"
