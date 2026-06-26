import cv2
import mediapipe as mp
import numpy as np
import os
import time

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.7)
mp_drawing = mp.solutions.drawing_utils

# Gestures to record (new ones that need real data)
GESTURES_TO_RECORD = [
    'Angry', 'Bad', 'Big', 'Book', 'Brother', 'Cold', 'Count', 'Doctor',
    'Drink', 'Eat', 'Family', 'Fast', 'Father', 'Food', 'Friend', 'Go',
    'Good', 'Goodbye', 'Happy', 'Hate', 'Help', 'Home', 'Hospital', 'Hot',
    'House', 'Like', 'Love', 'Money', 'Mother', 'Please', 'Read', 'Run',
    'Sad', 'School', 'Short', 'Sister', 'Sit', 'Sleep', 'Slow', 'Small',
    'Sorry', 'Stand', 'Tall', 'Thank You', 'Tired', 'Wake up', 'Walk',
    'Warm', 'Water', 'Work', 'Write', 'Coffee'
]

# Existing gestures (keep their data as is)
EXISTING_GESTURES = ['Hello', 'I Love You', 'No', 'Ok', 'Peace', 'Please be quiet', 'Yes', 'Stop']

def record_gesture(gesture_name, num_samples=400):
    """Record hand landmarks for a gesture"""
    cap = cv2.VideoCapture(0)
    recorded_samples = []
    
    print(f"\n{'='*60}")
    print(f"Recording gesture: {gesture_name}")
    print(f"{'='*60}")
    print(f"Samples to record: {num_samples}")
    print(f"\nInstructions:")
    print(f"1. Press 'SPACE' to start recording")
    print(f"2. Show the gesture '{gesture_name}' to the camera")
    print(f"3. Keep your hand in frame")
    print(f"4. Press 'SPACE' to stop or wait for auto-completion")
    print(f"5. Press 'Q' to skip this gesture")
    print(f"{'='*60}\n")
    
    recording = False
    
    while True:
        success, frame = cap.read()
        if not success:
            break
        
        # Flip for selfie view
        frame = cv2.flip(frame, 1)
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(frame_rgb)
        
        # Display status
        if recording:
            status_text = f"RECORDING: {len(recorded_samples)}/{num_samples}"
            color = (0, 255, 0)  # Green
        else:
            status_text = "Press SPACE to start recording (or Q to skip)"
            color = (0, 165, 255)  # Orange
        
        cv2.putText(frame, status_text, (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
        cv2.putText(frame, f"Gesture: {gesture_name}", (30, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # Draw hand landmarks
        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Record if recording mode is active
            if recording and len(result.multi_hand_landmarks) > 0:
                hand_landmarks = result.multi_hand_landmarks[0]
                landmarks = np.array([(landmark.x, landmark.y, landmark.z) 
                                     for landmark in hand_landmarks.landmark])
                recorded_samples.append(landmarks)
        
        cv2.imshow(f'Recording Gesture: {gesture_name}', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord(' '):  # Space bar to toggle recording
            recording = not recording
            if recording:
                print(f"✓ Recording started...")
            else:
                print(f"✓ Recording paused. Press SPACE to resume.")
        elif key == ord('q') or key == ord('Q'):  # Q to skip
            print(f"⊘ Gesture skipped!")
            cap.release()
            cv2.destroyAllWindows()
            return None
        
        # Auto-complete when enough samples collected
        if len(recorded_samples) >= num_samples:
            print(f"✓ Recording completed! ({len(recorded_samples)} samples collected)")
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    if len(recorded_samples) > 0:
        return np.array(recorded_samples)
    return None

def save_gesture_data(gesture_name, landmarks_array):
    """Save gesture data to file"""
    if landmarks_array is None:
        return False
    
    gesture_dir = 'gestures'
    file_path = os.path.join(gesture_dir, f'{gesture_name}.npy')
    
    np.save(file_path, landmarks_array)
    print(f"✓ Saved {gesture_name}: {len(landmarks_array)} samples")
    return True

def main():
    """Main recording workflow"""
    print("\n" + "="*60)
    print("REAL GESTURE RECORDING TOOL")
    print("="*60)
    print(f"\nThis tool will record REAL hand data for {len(GESTURES_TO_RECORD)} gestures")
    print(f"Each gesture needs ~400 samples for good accuracy\n")
    
    # Check if gesture directory exists
    if not os.path.exists('gestures'):
        os.makedirs('gestures')
    
    # Count completed gestures
    completed = 0
    skipped = 0
    
    for gesture in GESTURES_TO_RECORD:
        print(f"\n[{completed + skipped + 1}/{len(GESTURES_TO_RECORD)}] {gesture}")
        
        # Record gesture
        landmarks = record_gesture(gesture, num_samples=400)
        
        # Save if successful
        if landmarks is not None:
            save_gesture_data(gesture, landmarks)
            completed += 1
        else:
            skipped += 1
        
        print(f"\nProgress: {completed} completed, {skipped} skipped")
    
    print("\n" + "="*60)
    print("RECORDING COMPLETED!")
    print("="*60)
    print(f"Completed: {completed} gestures")
    print(f"Skipped: {skipped} gestures")
    print(f"\nNext steps:")
    print("1. Run: python preprocessing.py")
    print("2. Run: python app.py")
    print("3. Open: http://localhost:5000")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
