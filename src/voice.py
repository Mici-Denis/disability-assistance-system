"""Voce: reda fisiere mp3 (ElevenLabs). Interfata: say(name, cooldown)."""
import time

import config

VOICE_FILES = {
    "obstacol": "obstacol.mp3",
    "rosu": "rosu.mp3",
    "verde": "verde.mp3",
    "stins": "semafor_oprit.mp3",
}


class Voice:
    def __init__(self, enabled=True):
        self.last_said = {}
        self.ok = False
        if enabled:
            try:
                import pygame
                pygame.mixer.init()
                self.pygame = pygame
                self.ok = True
            except Exception as e:
                print("Voce dezactivata (pygame):", e)

    def say(self, name, cooldown):
        """Reda mesajul daca a trecut `cooldown` de la ultima lui redare si nu
        vorbeste deja altceva. Intoarce True daca l-a redat."""
        now = time.monotonic()
        if now - self.last_said.get(name, -1e9) < cooldown:
            return False
        if self.ok and self.pygame.mixer.music.get_busy():
            return False
        self.last_said[name] = now
        path = config.AUDIO_DIR / VOICE_FILES[name]
        print(f"[VOCE] {name}")
        if self.ok and path.exists():
            self.pygame.mixer.music.load(str(path))
            self.pygame.mixer.music.play()
        elif self.ok:
            print(f"  (lipseste fisierul {path.name})")
        return True