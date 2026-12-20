import sys
from pathlib import Path

import numpy as np
import cv2

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import alerts
import traffic_light


def make_light(color_bgr=None):
    img = np.zeros((120, 40, 3), np.uint8)
    if color_bgr is not None:
        cv2.circle(img, (20, 25 if color_bgr == (0, 0, 255) else 95), 12, color_bgr, -1)
    return img


def test_colors():
    box = (0, 0, 40, 120)
    assert traffic_light.classify(make_light((0, 0, 255)), box) == "rosu"
    assert traffic_light.classify(make_light((0, 255, 0)), box) == "verde"
    assert traffic_light.classify(make_light(None), box) == "stins"


def test_buzzer():
    assert alerts.buzzer_level(None) == "off"
    assert alerts.buzzer_level(450) == "off"
    assert alerts.buzzer_level(250) == "mediu"
    assert alerts.buzzer_level(99) == "aproape"


def test_voice_priority():
    assert alerts.choose_voice(50, "verde")[0] == "obstacol"
    assert alerts.choose_voice(300, "rosu")[0] == "rosu"
    assert alerts.choose_voice(300, None)[0] is None


if __name__ == "__main__":
    test_colors(); test_buzzer(); test_voice_priority()
    print("toate testele au trecut")