import mediapipe as mp # used for hand detection
import cv2 
import numpy as np
import time 

def detect_hands():
    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils

    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=2,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    )

    return mp, mp_hands, hands, mp_drawing

def get_wrist_coords(hand_landmarks, image_shape):
    h, w, _ = image_shape # height, width, channels
    wrist = hand_landmarks.landmark[0] 
    return int(wrist.x * w), int(wrist.y * h) # convert to pixel coordinates

def run_test():
    mp, mp_hands, hands, mp_drawing = detect_hands() 
    cap = cv2.VideoCapture(0)  # Use the default camera
    screenshot_counter = 0

    while cap.isOpened():
        success, image = cap.read()
        if not success:
            print("Ignoring empty camera frame.")
            continue

        image = cv2.cvtColor(cv2.flip(image, 1), cv2.COLOR_BGR2RGB)
        image.flags.writeable = False
        results = hands.process(image)

        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR) # Convert back to BGR for OpenCV

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    image, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # If two hands are detected → check how close wrists are
            if len(results.multi_hand_landmarks) == 2:
                x1, y1 = get_wrist_coords(results.multi_hand_landmarks[0], image.shape)
                x2, y2 = get_wrist_coords(results.multi_hand_landmarks[1], image.shape)

                # Calculate distance between wrists
                distance = np.linalg.norm(np.array([x1, y1]) - np.array([x2, y2]))

                # Visualize distance
                cv2.putText(image, f"Distance: {int(distance)}", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

                # If close enough → take screenshot
                if distance < 147:  # adjust threshold if needed
                    filename = f"SS_{screenshot_counter}.png"
                    cv2.imwrite(filename, image)
                    print(f"Screenshot saved as {filename}")
                    screenshot_counter += 1
                    time.sleep(1)  # avoid saving too many screenshots instantly

        cv2.imshow('Hand Detection', image)
        if cv2.waitKey(5) & 0xFF == 27:  # ESC to quit
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_test()
