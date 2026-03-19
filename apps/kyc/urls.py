from django.urls import path
from .views import kyc_upload_view, KYCUploadAPIView, kyc_home_view

urlpatterns = [
    path('', kyc_home_view, name='kyc_home'),
    path('doc-upload/', kyc_upload_view, name='kyc_upload'),
    path('api/upload-kyc/', KYCUploadAPIView.as_view(), name='kyc_api'),
    path('home/', kyc_home_view, name='kyc_home_redirect'),
]
