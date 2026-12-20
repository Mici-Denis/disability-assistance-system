"""Alege piesele: simulate (laptop) sau reale (Pi). Singurul loc unde se decide asta."""


def build(use_pi, camera_source=0):
    if use_pi:
        from camera import PiCamera
        from distance import ToFDistance
        from buzzer import BuzzerGPIO
        return PiCamera(), ToFDistance(), BuzzerGPIO()
    from camera import WebcamCamera
    from distance import SimulatedDistance
    from buzzer import BuzzerSim
    return WebcamCamera(camera_source), SimulatedDistance(), BuzzerSim()