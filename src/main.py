"""Disability Assistance System.

Taste: q = iesire, w = obiectul se apropie, s = se departeaza (doar in simulare).
Rulare:  python main.py                       (laptop, webcam)
         python main.py --video ../docs/t.mp4 (laptop, video)
         python main.py --pi                  (Raspberry Pi)
"""
import argparse
import time

import cv2

import alerts
import factory
import traffic_light
from detector import Detector
from voice import Voice

COLORS = {"rosu": (0, 0, 255), "verde": (0, 200, 0), "stins": (160, 160, 160)}


def pick_traffic_light(detections):
    lights = [d for d in detections if d["name"] == "traffic light"]
    return max(lights, key=lambda d: d["conf"]) if lights else None


def draw(frame, detections, light, light_state, status, light_info=""):
    for d in detections:
        x1, y1, x2, y2 = d["box"]
        color = (255, 200, 0)
        label = f'{d["name"]} {d["conf"]:.2f}'
        if d is light:
            color = COLORS[light_state]
            label = f"semafor: {light_state} {light_info}"
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        cv2.putText(frame, label, (x1, max(15, y1 - 5)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
    cv2.putText(frame, status, (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                (0, 255, 0), 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--camera", type=int, default=0)
    ap.add_argument("--video", type=str, default=None)
    ap.add_argument("--pi", action="store_true", help="foloseste hardware-ul Pi")
    ap.add_argument("--no-voice", action="store_true")
    ap.add_argument("--no-window", action="store_true", help="fara fereastra (Pi fara ecran)")
    args = ap.parse_args()

    source = args.video if args.video else args.camera
    camera, distance, buzzer = factory.build(args.pi, source)
    detector = Detector()
    voice = Voice(enabled=not args.no_voice)

    prev, fps = time.perf_counter(), 0.0
    try:
        while True:
            frame = camera.read()
            if frame is None:
                break

            detections = detector.detect(frame)
            light = pick_traffic_light(detections)
            light_state, red_f, green_f = (
                traffic_light.analyze(frame, light["box"]) if light
                else (None, 0.0, 0.0))

            dist_cm = distance.get_cm()
            level = alerts.buzzer_level(dist_cm)
            buzzer.set_level(level)
            message, cooldown = alerts.choose_voice(dist_cm, light_state)
            if message:
                voice.say(message, cooldown)

            now = time.perf_counter()
            dt, prev = now - prev, now
            if dt > 0:
                fps = 0.9 * fps + 0.1 / dt

            if not args.no_window:
                status = f"Distanta: {dist_cm} cm | buzzer: {level} | FPS: {fps:.1f}"
                draw(frame, detections, light, light_state, status,
                     f"r={red_f:.3f} v={green_f:.3f}")
                cv2.imshow("DAS (q iesire, w/s distanta)", frame)
                key = cv2.waitKey(1) & 0xFF
                if key == ord("q"):
                    break
                distance.handle_key(key)
    finally:
        buzzer.close()
        camera.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()