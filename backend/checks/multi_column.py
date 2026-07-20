import statistics

def check(doc):
    words = doc.words
    if len(words) < 10:
        return []

    x0s = [w["x0"] for w in words]
    bins = {}
    for x in x0s:
        bin_key = round(x / 50) * 50
        bins[bin_key] = bins.get(bin_key, 0) + 1

    sorted_bins = sorted(bins.items(), key=lambda x: x[1], reverse=True)
    if len(sorted_bins) >= 2:
        top1_count = sorted_bins[0][1]
        top2_count = sorted_bins[1][1]
        total = len(words)
        if top1_count / total > 0.3 and top2_count / total > 0.3:
            cluster1 = [x for x in x0s if round(x/50)*50 == sorted_bins[0][0]]
            cluster2 = [x for x in x0s if round(x/50)*50 == sorted_bins[1][0]]
            if abs(statistics.mean(cluster1) - statistics.mean(cluster2)) > 100:
                return [{
                    "type": "multi_column",
                    "severity": "medium",
                    "found": "The text appears to be laid out in two or more columns.",
                    "why": "Some ATS systems read text left‑to‑right, top‑to‑bottom. A multi‑column layout may cause sections to be read out of order, mixing unrelated content.",
                    "fix": "Reformat the resume to a single‑column layout, placing all content in a clear, linear order."
                }]
    return []