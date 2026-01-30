import albumentations as A

augmentor = A.Compose([
    A.HorizontalFlip(p=0.5),
    A.RandomBrightnessContrast(p=0.3),
    A.GaussianBlur(p=0.2),
    A.Rotate(limit=10, p=0.3),
], bbox_params=A.BboxParams(format='pascal_voc', label_fields=['labels']))
