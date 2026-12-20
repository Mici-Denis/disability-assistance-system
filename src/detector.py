"""Detectie obiecte cu YOLO. Intoarce o lista simpla de dictionare."""
import config


class Detector:
    def __init__(self, model_path=config.MODEL_PATH, imgsz=config.IMGSZ,
                 min_conf=config.MIN_CONF):
        from ultralytics import YOLO  # import aici: pornire mai rapida pentru teste
        self.model = YOLO(model_path)
        self.imgsz = imgsz
        self.min_conf = min_conf

    def detect(self, frame):
        """Returneaza [{'name': str, 'conf': float, 'box': (x1, y1, x2, y2)}, ...]"""
        result = self.model(frame, imgsz=self.imgsz, conf=self.min_conf,
                            verbose=False)[0]
        detections = []
        for box in result.boxes:
            x1, y1, x2, y2 = (int(v) for v in box.xyxy[0])
            detections.append({
                "name": self.model.names[int(box.cls[0])],
                "conf": float(box.conf[0]),
                "box": (x1, y1, x2, y2),
            })
        return detections