# Source - https://stackoverflow.com/a/24213099
# Posted by Renan Vilas Novas, modified by community. See post 'Timeline' for change history
# Retrieved 2026-02-19, License - CC BY-SA 3.0

import numpy as np
from PIL import ImageGrab
import cv2
from directkeys import PressKey, ReleaseKey, A, S, D, W
import pydirectinput
import vgamepad as vg
import time


def roi(img, vertices):
    mask = np.zeros_like(img)
    cv2.fillPoly(mask, [vertices], 255)
    masked = cv2.bitwise_and(img, mask)
    return masked


def process_img(original_image):
    processed_img = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
    processed_img = cv2.Canny(processed_img, threshold1=200, threshold2=300)
    vertices = np.array([[10, 500], [10, 300], [300, 200]
                            , [500, 200], [800, 300], [800, 500]], dtype=np.int32)

    processed_img = roi(processed_img, vertices)

    lines = cv2.HoughLinesP(processed_img, 1, np.pi / 180, 180, 180, 20, 15)

    return processed_img


def main():
    last_time = time.time()
    while (True):
        screen = cv2.cvtColor(np.array(ImageGrab.grab(bbox=(0, 0, 1024, 768)), dtype='uint8'), cv2.COLOR_BGR2RGB)
        new_screen = process_img(screen)
        cv2.imshow('window', new_screen)
        if cv2.waitKey(25) & 0xFF == ord('q'):
            cv2.destroyAllWindows()
            break
