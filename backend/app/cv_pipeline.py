import cv2
import numpy as np

# Placeholder: Detects sunlight in an image (dummy logic)
def detect_sunlight(image):
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    brightness = np.mean(hsv[:, :, 2])
    return brightness > 150

# Placeholder: Detects rain (dummy logic)
def detect_rain(image):
    # Dummy: Looks for grayish pixels
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    rain_score = np.mean(gray < 100)
    return rain_score > 0.3

# Placeholder: Detects wind (dummy logic)
def detect_wind(prev_image, curr_image):
    # Dummy: Compares frame difference
    diff = cv2.absdiff(prev_image, curr_image)
    movement = np.mean(diff)
    return movement > 10
