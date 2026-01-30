import os

def collect_image_xml_pairs(base_dir):
    pairs = []

    # ---------- NORMAL INSULATORS ----------
    normal_img_dir = os.path.join(base_dir, "Normal_Insulators", "images")
    normal_lbl_dir = os.path.join(base_dir, "Normal_Insulators", "labels")

    for img in os.listdir(normal_img_dir):
        if not img.endswith(".jpg"):
            continue
        xml = img.replace(".jpg", ".xml")
        xml_path = os.path.join(normal_lbl_dir, xml)
        if os.path.exists(xml_path):
            pairs.append({
                "image": os.path.join(normal_img_dir, img),
                "xmls": [xml_path],   # only insulator
                "source": "normal"
            })

    # ---------- DEFECTIVE INSULATORS ----------
    defect_img_dir = os.path.join(base_dir, "Defective_Insulators", "images")
    defect_ins_lbl = os.path.join(base_dir, "Defective_Insulators", "labels", "insulator")
    defect_def_lbl = os.path.join(base_dir, "Defective_Insulators", "labels", "defect")

    for img in os.listdir(defect_img_dir):
        if not img.endswith(".jpg"):
            continue

        xmls = []
        name = img.replace(".jpg", ".xml")

        ins_xml = os.path.join(defect_ins_lbl, name)
        def_xml = os.path.join(defect_def_lbl, name)

        if os.path.exists(ins_xml):
            xmls.append(ins_xml)
        if os.path.exists(def_xml):
            xmls.append(def_xml)

        if xmls:
            pairs.append({
                "image": os.path.join(defect_img_dir, img),
                "xmls": xmls,    # BOTH insulator + defect
                "source": "defective"
            })

    return pairs
