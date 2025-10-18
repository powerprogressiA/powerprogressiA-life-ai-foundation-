import numpy as np
import cv2

class SimulatedSensor:
    def __init__(self, frame_size=(320,240)):
        self.frame_size = frame_size

    def get_frame(self):
        w,h = self.frame_size
        img = np.zeros((h,w,3), dtype=np.uint8)
        cv2.rectangle(img, (50,40), (120,100), (255,255,255), -1)
        cv2.circle(img, (200,150), 20, (255,255,255), -1)
        return img

    def get_eeg(self, n_samples=256):
        t = np.linspace(0,1,n_samples)
        eeg = 10.0 * np.sin(2*np.pi*10*t) + np.random.normal(0,1,size=n_samples)
        return eeg.tolist()
