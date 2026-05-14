import sys
import time
from utils.ocr import run_ocr
from utils.extractor import extract_fields
from utils.detector import detect_signature_stamp
from utils.postprocess import normalize_fields
from utils.confidence import compute_confidence

def process_document(pdf_path):
    start = time.time()
    ocr_output = run_ocr(pdf_path)
    fields = extract_fields(ocr_output)
    sig_stamp = detect_signature_stamp(pdf_path)
    fields.update(sig_stamp)
    fields = normalize_fields(fields)
    confidence = compute_confidence(fields)
    latency = round(time.time() - start, 2)
    return {
        "doc_id": pdf_path.split("/")[-1],
        "fields": fields,
        "confidence": confidence,
        "processing_time_sec": latency,
        "cost_estimate_usd": 0.002
    }

if __name__ == "__main__":
    pdf_path = sys.argv[1]
    result = process_document(pdf_path)
    print(result)
