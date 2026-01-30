from collections import Counter

def dataset_stats(samples):
    counter = Counter()
    for s in samples:
        for o in s["objects"]:
            counter[o["class"]] += 1
    return counter
