from errors import TextExtractionFailure

def check(doc):
    if not doc.has_extractable_text():
        raise TextExtractionFailure("No extractable text found – file may be a scanned image.")
    return []