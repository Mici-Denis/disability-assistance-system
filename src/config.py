"""Setari centrale. Aici schimbi pragurile fara sa umbli prin restul codului."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "assets" / "audio"

# --- YOLO ---
MODEL_PATH = "yolo11n.pt"
IMGSZ = 320          # mai mic = mai repede (important pe Pi)
MIN_CONF = 0.40      # sub aceasta incredere ignoram detectia

# --- Distante (cm) ---
DIST_NEAR = 100      # sub 1 m: obstacol (buzzer rapid + voce)
DIST_FAR = 400       # peste 4 m: nimic (limita senzorului ToF)
DIST_START = 300     # distanta de pornire in simulare
DIST_STEP = 10       # cat se schimba la o apasare de tasta

# --- Semafor (HSV, OpenCV: H 0-179, S si V 0-255) ---
LIGHT_MIN_FRACTION = 0.01    # cat din cutie trebuie sa fie "aprins" ca sa conteze
LIGHT_MIN_S = 90
LIGHT_MIN_V = 210
RED_H_LOW, RED_H_HIGH = 12, 165      # rosu: H <= LOW sau H >= HIGH
GREEN_H_LOW, GREEN_H_HIGH = 35, 100  # verde: intre LOW si HIGH

# --- Voce ---
VOICE_COOLDOWN_S = 5.0       # nu repeta acelasi mesaj mai des de atat
OBSTACLE_COOLDOWN_S = 3.0

# --- Buzzer (frecventa Hz, durata beep ms, pauza intre beep-uri ms) ---
BUZZER_MEDIUM = (600, 100, 900)    # lent si grav
BUZZER_NEAR = (2000, 100, 150)     # rapid si ascutit

# --- Camera ---
FRAME_SIZE = (640, 480)

# --- Pi: pin GPIO pentru buzzer (numerotare BCM) ---
BUZZER_PIN = 18