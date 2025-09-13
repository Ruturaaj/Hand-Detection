# Hand Detection

This project uses **MediaPipe** and **OpenCV** to detect two hands in real time and automatically take a screenshot when the hands come close together.

---

## Functions

### `detect_hands()`
- Initializes MediaPipe hand detection and drawing utilities.
- Configures parameters like maximum number of hands and detection confidence.

### `get_wrist_coords(hand_landmarks, image_shape)`
- Extracts the wrist landmark (index 0) from a detected hand.
- Converts normalized coordinates to pixel values based on the frame size.

### `run_test()`
- Captures frames from the webcam and flips them for a mirror view.
- Processes each frame through MediaPipe to detect hands.
- Draws landmarks on the video feed.
- Calculates the distance between wrists if two hands are detected.
- Saves a screenshot automatically when the distance falls below a threshold.
- Displays live video feed with landmarks and distance.
- Exits when the **ESC** key is pressed.

---

## Workflow

1. **Capture Frame** – Read a frame from the webcam.
2. **Hand Detection** – Detect hands using MediaPipe and draw landmarks.
3. **Distance Calculation** – Measure distance between wrist points of two hands.
4. **Screenshot Capture** – Automatically save screenshot if hands are close.
5. **Display** – Show live feed with landmarks and distance.
6. **Exit** – Press **ESC** to quit.
