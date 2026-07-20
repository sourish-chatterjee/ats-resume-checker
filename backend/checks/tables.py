def check(doc):
    tables = doc.tables
    if not tables:
        return []
    return [{
        "type": "table",
        "severity": "medium",
        "found": f"Found {len(tables)} table(s) in the resume.",
        "why": "Some hiring systems have trouble reading information inside tables, which could mean part of your experience or skills section is missed.",
        "fix": "Replace the table(s) with plain text and bullet points."
    }]