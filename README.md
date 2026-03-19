# KYC Project

A Django-based KYC document verification project that lets users upload identity documents, run OCR on the uploaded image, and extract structured details for review.

This README assumes the project is deployed on Render.

## Features

- Upload and process PAN, Aadhaar, and Passport images
- Extract OCR text from uploaded documents
- Parse key KYC fields such as name, DOB, gender, and document number
- Store upload records in SQLite
- Provide both HTML pages and an API-based upload flow

## Tech Stack

- Django
- Django REST Framework
- docTR OCR
- OpenCV
- SQLite
- HTML, CSS, and JavaScript frontend

## Project Flow

1. User opens the home page.
2. User goes to the upload page and selects a document type.
3. User uploads an image.
4. The backend runs OCR on the image.
5. The app extracts relevant values depending on the document type.
6. The extracted data and raw OCR text are returned and shown in the UI.

## Supported Documents

- PAN Card
- Aadhaar Card
- Passport

## Main Routes

- `/` - Home page
- `/home/` - Home page alias
- `/doc-upload/` - Upload page
- `/api/upload-kyc/` - OCR upload API endpoint
- `/admin/` - Django admin

## API Overview

### `POST /api/upload-kyc/`

Uploads a KYC image and returns extracted OCR data.

### Form Data

- `image`: image file
- `doc_type`: one of `PAN`, `AADHAAR`, or `PASSPORT`

### Example Response

```json
{
  "document_type": "PAN",
  "extracted_data": {
    "name": "Sample Name",
    "father_name": "Sample Father",
    "dob": "01/01/2000",
    "pan_number": "ABCDE1234F"
  },
  "raw_text": "Sample OCR text",
  "record_id": 1
}
```

## Render Deployment

This project is assumed to be hosted on Render as a Django web service.

Example production URL:

```text
https://your-render-service.onrender.com
```

After deployment, the app should be available from the root route and the OCR upload API should be accessible at:

```text
https://your-render-service.onrender.com/api/upload-kyc/
```

## Local Development

Typical local workflow:

```bash
python manage.py migrate
python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/
```

## App Structure

```text
kyc_project/
|- apps/kyc/
|  |- models.py
|  |- serializers.py
|  |- urls.py
|  |- utils.py
|  |- views.py
|  |- ocr_engine.py
|- kyc_project/
|  |- settings.py
|  |- urls.py
|  |- wsgi.py
|- templates/
|  |- kyc_home.html
|  |- kyc_upload.html
|- media/
|- manage.py
```

## Notes

- Uploaded files are stored under the `media/` directory.
- OCR quality depends heavily on image clarity.
- This project is best suited for demos, experiments, and learning unless production hardening is added.
- Real KYC documents should be handled carefully and never exposed publicly.
