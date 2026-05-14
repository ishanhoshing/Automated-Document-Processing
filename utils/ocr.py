from paddleocr import PaddleOCR
from pdf2image import convert_from_path
import numpy as np

ocr = PaddleOCR(use_angle_cls=True, lang='en')

def run_ocr(pdf_path):
    images = convert_from_path(pdf_path)
    results = []
    for img in images:
        img = np.array(img)
        ocr_result = ocr.ocr(img, cls=True)
        results.extend(ocr_result)
    return results
