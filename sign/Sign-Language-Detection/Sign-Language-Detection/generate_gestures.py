import numpy as np
import cv2
import mediapipe as mp
import os
from pathlib import Path

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.7)

# Define new gestures to capture
GESTURES = [
    'Hello',
    'Goodbye',
    'Thank You',
    'Yes',
    'No',
    'Help',
    'Love',
    'Thank You',
    'Good',
    'Bad',
    'Stop',
    'Go',
    'Water',
    'Food',
    'Sleep',
    'Happy',
    'Sad',
    'Ok',
    'Peace',
    'Please be quiet'
]

def capture_gesture(gesture_name, samples=30):
    """Capture hand landmarks for a specific gesture"""
    cap = cv2.VideoCapture(0)
    gesture_landmarks = []
    
    print(f"\n{'='*50}")
    print(f"Capturing gesture: {gesture_name}")
    print(f"{'='*50}")
    print(f"Press 'SPACE' to start/stop capturing samples")
    print(f"Press 'ESC' to skip this gesture")
    print(f"Need to capture {samples} samples")
    
    capturing = False
    sample_count = 0
    
    while True:
        success, frame = cap.read()
        if not success:
            break
        
        # Flip the frame for selfie view
        frame = cv2.flip(frame, 1)
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(frame_rgb)
        
        # Display instructions
        if capturing:
            cv2.putText(frame, f"Capturing: {sample_count}/{samples}", (30, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "Press SPACE to start", (30, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
        cv2.putText(frame, f"Gesture: {gesture_name}", (30, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # Capture landmarks if hands are detected and we're capturing
        if result.multi_hand_landmarks and capturing:
            for hand_landmarks in result.multi_hand_landmarks:
                landmarks = np.array([(landmark.x, landmark.y, landmark.z) 
                                     for landmark in hand_landmarks.landmark])
                gesture_landmarks.append(landmarks)
                sample_count += 1
                
                if sample_count >= samples:
                    capturing = False
        
        # Draw hand landmarks on frame
        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                for landmark in hand_landmarks.landmark:
                    x = int(landmark.x * frame.shape[1])
                    y = int(landmark.y * frame.shape[0])
                    cv2.circle(frame, (x, y), 3, (0, 255, 0), -1)
        
        cv2.imshow(f"Capturing {gesture_name}", frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord(' '):
            capturing = not capturing
            if capturing:
                print(f"Started capturing {gesture_name}...")
            else:
                print(f"Paused capturing {gesture_name}...")
        elif key == 27:  # ESC
            print(f"Skipped {gesture_name}")
            cap.release()
            cv2.destroyAllWindows()
            return None
        
        if sample_count >= samples:
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    if gesture_landmarks:
        return np.array(gesture_landmarks)
    return None

def save_gesture_data(gesture_name, landmarks, gesture_dir='gestures'):
    """Save captured gesture landmarks"""
    os.makedirs(gesture_dir, exist_ok=True)
    
    # Save raw landmarks
    filepath = os.path.join(gesture_dir, f"{gesture_name}.npy")
    np.save(filepath, landmarks)
    print(f"✓ Saved raw data: {filepath}")
    
    # Save preprocessed landmarks
    preprocessed = preprocess_landmarks(landmarks)
    preprocessed_filepath = os.path.join(gesture_dir, f"preprocessed_{gesture_name}.npy")
    np.save(preprocessed_filepath, preprocessed)
    print(f"✓ Saved preprocessed data: {preprocessed_filepath}")

def preprocess_landmarks(landmarks):
    """Normalize landmarks"""
    preprocessed_samples = []
    
    for sample in landmarks:
        # Center the landmarks
        mean = np.mean(sample, axis=0)
        centered = sample - mean
        
        # Scale the landmarks
        std_dev = np.std(centered)
        if std_dev > 0:
            normalized = centered / std_dev
        else:
            normalized = centered
        
        preprocessed_samples.append(normalized)
    
    return np.array(preprocessed_samples)

def main():
    gesture_dir = 'gestures'
    os.makedirs(gesture_dir, exist_ok=True)
    
    print("\n" + "="*50)
    print("GESTURE CAPTURE TOOL")
    print("="*50)
    print(f"Total gestures to capture: {len(GESTURES)}")
    print("="*50)
    
    for gesture in GESTURES:
        # Check if gesture already exists
        gesture_path = os.path.join(gesture_dir, f"preprocessed_{gesture}.npy")
        if os.path.exists(gesture_path):
            response = input(f"\n{gesture} already exists. Recapture? (y/n): ").lower()
            if response != 'y':
                print(f"Skipping {gesture}")
                continue
        
        landmarks = capture_gesture(gesture, samples=30)
        if landmarks is not None and len(landmarks) > 0:
            save_gesture_data(gesture, landmarks, gesture_dir)
            print(f"✓ Successfully saved {gesture}\n")
        else:
            print(f"✗ Failed to capture {gesture}\n")

if __name__ == "__main__":
    main()
