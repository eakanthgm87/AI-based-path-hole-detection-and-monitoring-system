from django.contrib import admin
from .models import Report

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('id','status','confidence','uploaded_at','latitude','longitude')
    readonly_fields = ('uploaded_at',)
