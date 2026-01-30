import cv2

def preprocess_image(img_path, size):
    img = cv2.imread(img_path)
    img = cv2.resize(img, size)
    img = img / 255.0
    return img
