from django.db import models

class GovernmentService(models.Model):
    class State(models.TextChoices):
        ANDHRA_PRADESH = "AP", "Andhra Pradesh"
        TELANGANA = "TS", "Telangana"
        KARNATAKA = "KA", "Karnataka"
        ALL_INDIA = "ALL", "All India"

    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    state = models.CharField(max_length=10, choices=State.choices, default=State.ANDHRA_PRADESH)
    department = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    eligibility = models.TextField()
    application_process = models.TextField()
    fees = models.CharField(max_length=200, blank=True)
    processing_time = models.CharField(max_length=200, blank=True)
    official_url = models.URLField(blank=True)
    source_name = models.CharField(max_length=250)
    source_url = models.URLField()
    last_verified = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class ServiceRequirement(models.Model):
    service = models.ForeignKey(GovernmentService, on_delete=models.CASCADE, related_name="requirements")
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    required = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return f"{self.service.name} - {self.name}"
