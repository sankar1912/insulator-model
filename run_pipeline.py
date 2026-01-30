from stages.ingest import collect_image_xml_pairs
from stages.validate import is_valid
from stages.stats import dataset_stats
from stages.split import split_dataset
from config import RAW_DATA_DIR
from tqdm import tqdm
from stages.parse_xml import parse_voc_multiple


def main():
    print("🔹 Stage 1: Collecting image-XML pairs")
    pairs = collect_image_xml_pairs(RAW_DATA_DIR)
    print(f"✔ Found {len(pairs)} image-label pairs")
    normal = [p for p in pairs if p["source"] == "normal"]
    defective = [p for p in pairs if p["source"] == "defective"]

    print(f"Normal samples   : {len(normal)}")
    print(f"Defective samples: {len(defective)}")


    print("\n🔹 Stage 2: Parsing XML annotations")
    samples = []
    for p in tqdm(pairs):
        sample = parse_voc_multiple(p["xmls"], p["image"])

        if is_valid(sample):
            samples.append(sample)

    print(f"✔ Valid samples: {len(samples)}")

    print("\n🔹 Stage 3: Dataset statistics")
    stats = dataset_stats(samples)
    for k, v in stats.items():
        print(f"  {k}: {v}")

    print("\n🔹 Stage 4: Splitting dataset")
    train, val, test = split_dataset(samples)
    print(f"Train: {len(train)}, Val: {len(val)}, Test: {len(test)}")

    print("\n✅ PIPELINE DATA PREPARATION COMPLETE")

if __name__ == "__main__":
    main()
