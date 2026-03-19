from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import KYCUploadSerializer
from .ocr_engine import run_ocr
from .utils import extract_pan, extract_aadhaar, extract_passport
from .models import KYCRecord  # ✅ IMPORTANT

from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt


@method_decorator(csrf_exempt, name='dispatch')
class KYCUploadAPIView(APIView):

    def post(self, request):

        serializer = KYCUploadSerializer(data=request.data)

        if serializer.is_valid():
            instance = serializer.save()

            image_path = instance.image.path

            # 🔍 OCR
            text = run_ocr(image_path)

            # 📌 Get document type from frontend
            doc_type = request.data.get("doc_type")

            # 🧠 Extract based on type
            if doc_type == "PAN":
                data = extract_pan(text)

            elif doc_type == "AADHAAR":
                data = extract_aadhaar(text)

            elif doc_type == "PASSPORT":
                data = extract_passport(text)

            else:
                data = {}

            # ✅ SAVE EXTRACTED DATA INTO DB
            instance.doc_type = doc_type
            instance.name = data.get("name")
            instance.father_name = data.get("father_name")
            instance.dob = data.get("dob")
            instance.gender = data.get("gender")

            instance.pan_number = data.get("pan_number")
            instance.aadhaar_number = data.get("aadhaar_number")
            instance.passport_number = data.get("passport_number")

            instance.raw_text = text
            instance.confidence = data.get("confidence")

            instance.save()

            # ✅ RESPONSE
            return Response({
                "document_type": doc_type,
                "extracted_data": data,
                "raw_text": text,
                "record_id": instance.id   # 🔥 useful for tracking
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 🌐 HTML View
def kyc_upload_view(request):
    return render(request, "kyc_upload.html")

def kyc_home_view(request):
    return render(request, "kyc_home.html")