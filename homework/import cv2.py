import cv2
import numpy as np

def apply_filter(image, filter_type):
    img = image.copy()
    if filter_type == 'red tint':
        img[:, :, 0] = 0  
    elif filter_type == 'green tint':
        img[:, :, 0] = 0  
        img[:, :, 2] = 0  
    elif filter_type == 'blue tint':
        img[:, :, 0] = 0  
        img[:, :, 1] = 0  
    elif filter_type == "sobel edge detection":
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        img = cv2.bitwise_or(sobelx.astype(np.uint8), sobely.astype(np.uint8))
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    elif filter_type == "canny edge detection":
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        can = cv2.Canny(gray, 100, 200)
        img = cv2.cvtColor(can, cv2.COLOR_GRAY2BGR)
    elif filter_type == "cartoon":
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        img = cv2.medianBlur(img, 5)
        edges = cv2.adaptiveThreshold(
            gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9
            )
        color = cv2.bilateralFilter(img, 9, 300, 300)
        img = cv2.bitwise_and(color, color, mask=edges)
    return img

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return ()
    filter_type = 'original'
    print('')
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame.")
            break
        filtered_frame = apply_filter(frame, filter_type)
        cv2.imshow('Filtered Webcam Feed', filtered_frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
