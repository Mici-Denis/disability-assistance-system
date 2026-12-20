"""Sursa distantei. Aceeasi interfata pentru simulare (laptop) si senzorul real (Pi).

Interfata: get_cm() -> distanta in cm (sau None daca nu exista masuratoare).
"""
import config


class SimulatedDistance:
    """Pe laptop: w = obiectul se apropie, s = se departeaza."""

    def __init__(self):
        self.cm = config.DIST_START

    def handle_key(self, key):
        if key == ord("w"):
            self.cm = max(10, self.cm - config.DIST_STEP)
        elif key == ord("s"):
            self.cm = min(config.DIST_FAR, self.cm + config.DIST_STEP)

    def get_cm(self):
        return self.cm


class ToFDistance:
    """Pe Pi: VL53L1X pe I2C. NETESTAT pe hardware real; se verifica pe Pi."""

    def __init__(self):
        import VL53L1X  # pip install vl53l1x
        self.tof = VL53L1X.VL53L1X(i2c_bus=1, i2c_address=0x29)
        self.tof.open()
        self.tof.start_ranging(3)  # 1=scurt, 2=mediu, 3=lung

    def handle_key(self, key):
        pass

    def get_cm(self):
        mm = self.tof.get_distance()
        return mm / 10.0 if mm and mm > 0 else None