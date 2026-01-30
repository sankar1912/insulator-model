def is_valid(sample):
    w, h = sample["width"], sample["height"]
    valid_objs = []

    for obj in sample["objects"]:
        xmin, ymin, xmax, ymax = obj["bbox"]
        if xmin < 0 or ymin < 0:
            continue
        if xmax > w or ymax > h:
            continue
        if xmax <= xmin or ymax <= ymin:
            continue
        valid_objs.append(obj)

    sample["objects"] = valid_objs
    return len(valid_objs) > 0
