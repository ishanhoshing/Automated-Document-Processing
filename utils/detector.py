def detect_signature_stamp(pdf_path):
    return {
        "signature": {"present": True, "bbox": [100,200,300,250]},
        "stamp": {"present": True, "bbox": [400,500,550,650]}
    }
