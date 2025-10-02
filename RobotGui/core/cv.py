import cv2

class Camera:
    def __init__(self):
        self._capture = cv2.VideoCapture(0)

        if not self._capture.isOpened():
            raise Exception("Could not open webcam")
        
    @property
    def frame(self):
        cond,rframe = self._capture.read()
        
        if not cond:
            raise Exception("Could not capture frame from webcam")
        
        return rframe