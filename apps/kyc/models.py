from django.db import models

class KYCRecord(models.Model):
    image = models.ImageField(upload_to="kyc/")
    doc_type = models.CharField(max_length=20)

    name = models.CharField(max_length=100, null=True, blank=True)
    father_name = models.CharField(max_length=100, null=True, blank=True)
    dob = models.CharField(max_length=20, null=True, blank=True)

    pan_number = models.CharField(max_length=20, null=True, blank=True)
    aadhaar_number = models.CharField(max_length=20, null=True, blank=True)
    passport_number = models.CharField(max_length=20, null=True, blank=True)

    gender = models.CharField(max_length=10, null=True, blank=True)

    raw_text = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.doc_type} - {self.id}"