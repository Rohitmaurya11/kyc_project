from django.contrib import admin
from .models import KYCRecord


@admin.register(KYCRecord)
class KYCAdmin(admin.ModelAdmin):
    list_display = ("id", "doc_type", "name", "pan_number", "aadhaar_number", "created_at")
    search_fields = ("name", "pan_number", "aadhaar_number")