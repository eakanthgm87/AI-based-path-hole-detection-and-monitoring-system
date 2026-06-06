from rest_framework import serializers
from .models import Report

class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = ["id", "image", "uploaded_at", "latitude", "longitude",
                  "status", "confidence", "notes"]
