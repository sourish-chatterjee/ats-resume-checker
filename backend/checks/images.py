def check(doc):
    imgs = doc.images
    if not imgs:
        return []
    return [{
        "type": "image",
        "severity": "low",
        "found": f"Found {len(imgs)} image(s) or graphic(s) embedded in the resume.",
        "why": "Images may be ignored or misread by some applicant tracking systems, especially if they contain text.",
        "fix": "Replace images with plain text content. If an image shows a chart, describe it in words instead."
    }]