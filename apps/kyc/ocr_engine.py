import cv2
from doctr.io import DocumentFile
from doctr.models import ocr_predictor

# Load once (VERY IMPORTANT)
model = ocr_predictor(pretrained=True, assume_straight_pages=True)


def preprocess_image(image_path):
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return gray  # keep it simple for docTR


def run_ocr(image_path):

    processed = preprocess_image(image_path)

    temp_path = "temp.jpg"
    cv2.imwrite(temp_path, processed)

    doc = DocumentFile.from_images(temp_path)

    result = model(doc)
    result_json = result.export()

    lines = []

    for page in result_json["pages"]:
        for block in page["blocks"]:
            for line in block["lines"]:
                line_text = " ".join([w["value"] for w in line["words"]])
                lines.append(line_text)

    return "\n".join(lines)