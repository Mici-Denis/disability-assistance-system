"""Logica de alerta. Functii pure, usor de testat.

Prioritate: 1 obstacol, 2 semafor, 3 trecere (inca neimplementat).
"""
import config


def buzzer_level(distance_cm):
    if distance_cm is None or distance_cm >= config.DIST_FAR:
        return "off"
    if distance_cm < config.DIST_NEAR:
        return "aproape"
    return "mediu"


def choose_voice(distance_cm, light_state):
    """Returneaza (mesaj, cooldown) sau (None, 0)."""
    if distance_cm is not None and distance_cm < config.DIST_NEAR:
        return "obstacol", config.OBSTACLE_COOLDOWN_S
    if light_state in ("rosu", "verde", "stins"):
        return light_state, config.VOICE_COOLDOWN_S
    return None, 0