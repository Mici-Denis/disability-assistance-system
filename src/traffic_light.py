"""Culoarea semaforului, din pixelii din interiorul cutiei detectate de YOLO.

Rezultat: "rosu", "verde" sau "stins" (nicio lumina aprinsa = semafor care nu merge).
Galbenul nu e tratat separat (in afara scopului); se considera "stins".
"""
import cv2
import numpy as np

import config


def analyze(frame, box):
    """Returneaza (stare, fractie_rosu, fractie_verde)."""
    x1, y1, x2, y2 = box
    h, w = frame.shape[:2]
    x1, y1 = max(0, x1), max(0, y1)
    x2, y2 = min(w, x2), min(h, y2)
    crop = frame[y1:y2, x1:x2]
    if crop.size == 0:
        return "stins", 0.0, 0.0

    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
    hue, sat, val = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    lit = (sat >= config.LIGHT_MIN_S) & (val >= config.LIGHT_MIN_V)

    red = lit & ((hue <= config.RED_H_LOW) | (hue >= config.RED_H_HIGH))
    green = lit & (hue >= config.GREEN_H_LOW) & (hue <= config.GREEN_H_HIGH)

    total = crop.shape[0] * crop.shape[1]
    red_frac = np.count_nonzero(red) / total
    green_frac = np.count_nonzero(green) / total

    if max(red_frac, green_frac) < config.LIGHT_MIN_FRACTION:
        return "stins", red_frac, green_frac
    return ("rosu" if red_frac >= green_frac else "verde"), red_frac, green_frac


def classify(frame, box):
    return analyze(frame, box)[0]