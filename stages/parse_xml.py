import xml.etree.ElementTree as ET

def parse_voc_multiple(xml_paths, image_path):
    objects = []
    width = height = None

    for xml_path in xml_paths:
        tree = ET.parse(xml_path)
        root = tree.getroot()

        if width is None:
            size = root.find("size")
            width = int(size.find("width").text)
            height = int(size.find("height").text)

        for obj in root.findall("object"):
            cls = obj.find("name").text
            box = obj.find("bndbox")
            bbox = [
                int(box.find("xmin").text),
                int(box.find("ymin").text),
                int(box.find("xmax").text),
                int(box.find("ymax").text),
            ]
            objects.append({"class": cls, "bbox": bbox})

    return {
        "image_path": image_path,
        "width": width,
        "height": height,
        "objects": objects
    }
