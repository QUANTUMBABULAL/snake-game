# hand_tracker.py

import cv2
import mediapipe as mp

class HandTracker:
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        self.hands = mp.solutions.hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.prev_x = None
        self.prev_y = None

    def get_direction(self):
        success, img = self.cap.read()
        if not success:
            return None, img

        img = cv2.flip(img, 1)
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb)

        if results.multi_hand_landmarks:
            hand = results.multi_hand_landmarks[0]
            lm = hand.landmark[9]  # Center of palm
            h, w, _ = img.shape
            cx, cy = int(lm.x * w), int(lm.y * h)

            direction = None
            if self.prev_x is not None:
                dx = cx - self.prev_x
                dy = cy - self.prev_y
                threshold = 20

                if abs(dx) > abs(dy):
                    if dx > threshold:
                        direction = "RIGHT"
                    elif dx < -threshold:
                        direction = "LEFT"
                else:
                    if dy > threshold:
                        direction = "DOWN"
                    elif dy < -threshold:
                        direction = "UP"

            self.prev_x, self.prev_y = cx, cy
            return direction, img

        return None, img

    def release(self):
        self.cap.release()
        cv2.destroyAllWindows()
