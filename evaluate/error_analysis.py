def analyze_false_negatives(preds, gts):
    misses = []
    for gt in gts:
        if gt not in preds:
            misses.append(gt)
    return misses
