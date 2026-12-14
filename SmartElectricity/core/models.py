from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = [("consumer","Consumer"),("officer","Department Officer"),("admin","Admin")]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="consumer")
    phone = models.CharField(max_length=15, blank=True)
    def __str__(self): return f"{self.user.username} ({self.role})"

class Meter(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="meters")
    meter_number = models.CharField(max_length=30, unique=True)
    location = models.CharField(max_length=160)
    tariff_per_unit = models.DecimalField(max_digits=8, decimal_places=2, default=6.50)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.meter_number

class Reading(models.Model):
    meter = models.ForeignKey(Meter, on_delete=models.CASCADE, related_name="readings")
    reading_date = models.DateField()
    units = models.DecimalField(max_digits=10, decimal_places=2, help_text="Electricity consumed in kWh")
    previous_units = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    source = models.CharField(max_length=20, default="manual")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-reading_date", "-id"]
        unique_together = ("meter", "reading_date")
    @property
    def cost(self): return self.units * self.meter.tariff_per_unit
    def __str__(self): return f"{self.meter} - {self.reading_date}"

class Alert(models.Model):
    STATUS = [("pending","Pending review"),("investigating","Investigating"),("resolved","Resolved"),("false_alarm","False alarm")]
    meter = models.ForeignKey(Meter, on_delete=models.CASCADE)
    reading = models.ForeignKey(Reading, on_delete=models.CASCADE)
    score = models.FloatField(default=0)
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    reviewed_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    def __str__(self): return f"Alert {self.id} - {self.meter}"
