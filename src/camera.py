"""Sursa de imagine. Interfata: read() -> cadru BGR sau None, close()."""
import cv2

import config


class WebcamCamera:
    """Laptop: webcam sau fisier video."""

    def __init__(self, source=0):
        self.cap = cv2.VideoCapture(source)
        if not self.cap.isOpened():
            raise RuntimeError("Nu pot deschide sursa video")

    def read(self):
        ok, frame = self.cap.read()
        return frame if ok else None

    def close(self):
        self.cap.release()


class PiCamera:
    """Raspberry Pi: camera IMX219 prin Picamera2. NETESTAT pe hardware real."""

    def __init__(self):
        from picamera2 import Picamera2
        self.cam = Picamera2()
        cfg = self.cam.create_preview_configuration(
            main={"size": config.FRAME_SIZE, "format": "BGR888"})
        self.cam.configure(cfg)
        self.cam.start()

    def read(self):
        return self.cam.capture_array()

    def close(self):
        self.cam.stop()