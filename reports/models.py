from django.db import models
from django.utils import timezone

class Report(models.Model):
    STATUS_CHOICES = [
        ('intact', 'Intact'),
        ('destroyed', 'Destroyed'),
        ('unknown', 'Unknown'),
    ]

    image = models.ImageField(upload_to='reports/%Y/%m/%d/')
    uploaded_at = models.DateTimeField(default=timezone.now)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='unknown')
    confidence = models.FloatField(null=True, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"Report {self.id} - {self.status} ({self.uploaded_at})"
    

