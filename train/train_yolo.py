from ultralytics import YOLO

model = YOLO("yolov8s.pt")

model.train(
    data="insulator.yaml",
    epochs=50,
    imgsz=640,
    batch=16,
    patience=10
)
