"""Buzzer. Interfata: set_level("off" | "mediu" | "aproape"), close()."""
import threading
import time

import config


class BuzzerSim:
    """Laptop (Windows): beep-uri cu winsound. Ritm si ton depind de nivel."""

    def __init__(self):
        self.level = "off"
        self._stop = False
        try:
            import winsound
            self._beep = winsound.Beep
        except ImportError:
            self._beep = None
        threading.Thread(target=self._run, daemon=True).start()

    def set_level(self, level):
        self.level = level

    def close(self):
        self._stop = True

    def _run(self):
        while not self._stop:
            if self.level == "mediu":
                freq, dur, pause = config.BUZZER_MEDIUM
            elif self.level == "aproape":
                freq, dur, pause = config.BUZZER_NEAR
            else:
                time.sleep(0.05)
                continue
            if self._beep:
                self._beep(freq, dur)
            time.sleep(pause / 1000)


class BuzzerGPIO:
    """Pi: buzzer activ pe un pin GPIO (gpiozero). NETESTAT pe hardware real.
    Un buzzer activ are un singur ton, deci difera doar ritmul. Pentru ton
    diferit ai nevoie de buzzer pasiv (se schimba aici, doar in acest fisier)."""

    def __init__(self):
        from gpiozero import Buzzer
        self.buz = Buzzer(config.BUZZER_PIN)
        self.level = "off"

    def set_level(self, level):
        if level == self.level:
            return
        self.level = level
        if level == "mediu":
            self.buz.beep(on_time=0.1, off_time=0.9, background=True)
        elif level == "aproape":
            self.buz.beep(on_time=0.1, off_time=0.15, background=True)
        else:
            self.buz.off()

    def close(self):
        self.buz.off()