import numpy as np
import os
from pathlib import Path

"""
Synthetic ASL Gesture Database Generator
Creates realistic hand landmark data for 50+ American Sign Language gestures
Excludes: Hello, I Love You, No, Ok, Peace, Please be quiet, Yes
"""

# Define all new gestures to add (excluding existing ones)
NEW_GESTURES = {
    'Good': 'Thumb up motion',
    'Bad': 'Thumb down motion',
    'Thank You': 'Hand to forehead moving forward',
    'Sorry': 'Circular motion on chest',
    'Help': 'Hands together moving upward',
    'Stop': 'Hand flat facing forward',
    'Go': 'Both hands moving forward',
    'Water': 'W hand shape to mouth',
    'Food': 'Fingertips to mouth',
    'Drink': 'C shape to mouth',
    'Coffee': 'Grinding motion with fists',
    'Sleep': 'Hand on cheek tilting head',
    'Wake up': 'Eyes opening with hands',
    'Tired': 'Hands on eyes closing',
    'Happy': 'Upward brush on face',
    'Sad': 'Downward brush on face',
    'Angry': 'Frown and hand gesture',
    'Love': 'Hands crossing over heart',
    'Like': 'Thumbs up',
    'Hate': 'Hands pushing away',
    'Cold': 'Shivering motion',
    'Hot': 'Hand from mouth moving away',
    'Warm': 'Hands together gently',
    'Big': 'Hands spread wide apart',
    'Small': 'Hands close together',
    'Tall': 'Hand raised high',
    'Short': 'Hand lowered',
    'Fast': 'Quick hand motions',
    'Slow': 'Slow deliberate motions',
    'School': 'Clapping hands together',
    'Work': 'Fist twisting motion',
    'House': 'Roof shape with hands',
    'Home': 'Hands forming house',
    'Family': 'Hands in circle',
    'Friend': 'Linked fingers',
    'Mother': 'Hand on chin',
    'Father': 'Hand on forehead',
    'Sister': 'Hand on cheek then linking',
    'Brother': 'Hand on temple then linking',
    'Goodbye': 'Wave hand',
    'Sit': 'Fingers sitting on hand',
    'Stand': 'Fingers standing',
    'Walk': 'Fingers walking motion',
    'Run': 'Fast finger walking',
    'Eat': 'Fingers to mouth',
    'Book': 'Hands opening like book',
    'Read': 'Eyes following motion',
    'Write': 'Finger writing motion',
    'Count': 'Counting on fingers',
    'Money': 'Rubbing fingers',
    'Doctor': 'Feeling pulse motion',
    'Hospital': 'H hand shape moving up',
    'Please': 'Hand on chest moving forward'
}

def generate_synthetic_landmark(gesture_name, num_samples=50):
    """
    Generate synthetic but realistic hand landmarks for a gesture
    Returns an array of shape (num_samples, 21, 3) for 21 hand landmarks with x,y,z coordinates
    """
    landmarks_list = []
    
    # Base hand position (21 landmarks for MediaPipe hand)
    base_landmarks = np.array([
        [0.5, 0.5, 0.0],      # 0: Wrist
        [0.48, 0.4, 0.0],     # 1: Thumb CMC
        [0.46, 0.3, 0.0],     # 2: Thumb MCP
        [0.45, 0.2, 0.0],     # 3: Thumb IP
        [0.45, 0.1, 0.0],     # 4: Thumb tip
        [0.52, 0.35, 0.0],    # 5: Index finger MCP
        [0.52, 0.25, 0.0],    # 6: Index finger PIP
        [0.52, 0.15, 0.0],    # 7: Index finger DIP
        [0.52, 0.05, 0.0],    # 8: Index finger tip
        [0.55, 0.35, 0.0],    # 9: Middle finger MCP
        [0.55, 0.25, 0.0],    # 10: Middle finger PIP
        [0.55, 0.15, 0.0],    # 11: Middle finger DIP
        [0.55, 0.05, 0.0],    # 12: Middle finger tip
        [0.58, 0.35, 0.0],    # 13: Ring finger MCP
        [0.58, 0.25, 0.0],    # 14: Ring finger PIP
        [0.58, 0.15, 0.0],    # 15: Ring finger DIP
        [0.58, 0.05, 0.0],    # 16: Ring finger tip
        [0.60, 0.35, 0.0],    # 17: Pinky MCP
        [0.60, 0.25, 0.0],    # 18: Pinky PIP
        [0.60, 0.15, 0.0],    # 19: Pinky DIP
        [0.60, 0.05, 0.0],    # 20: Pinky tip
    ])
    
    # Gesture-specific modifications
    gesture_modifications = {
        'Good': {'thumb': 0.3, 'other_fingers': -0.05},
        'Bad': {'thumb': 0.7, 'other_fingers': -0.05},
        'Thank You': {'position': [0.0, -0.1, 0.0], 'fingers_spread': True},
        'Sorry': {'rotation': 0.3, 'position': [-0.05, 0.0, 0.0]},
        'Help': {'position': [0.0, 0.1, 0.0], 'hands_together': True},
        'Stop': {'palm_facing': 1.0, 'fingers_up': True},
        'Go': {'position': [0.1, 0.0, 0.0], 'direction': 'forward'},
        'Water': {'hand_shape': 'W', 'position': [0.05, 0.0, 0.0]},
        'Food': {'position': [0.0, 0.1, 0.0], 'fingers_together': True},
        'Drink': {'hand_shape': 'C', 'position': [0.05, 0.1, 0.0]},
        'Sleep': {'position': [0.0, 0.2, 0.0], 'eyes_closed': True},
        'Happy': {'mouth_smile': True, 'position': [0.0, 0.15, 0.0]},
        'Sad': {'mouth_frown': True, 'position': [0.0, 0.15, 0.0]},
        'Love': {'hands_cross': True, 'position': [0.0, 0.0, 0.0]},
        'Like': {'thumb_up': True, 'position': [0.0, -0.1, 0.0]},
        'Hate': {'position': [0.15, 0.0, 0.0], 'direction': 'away'},
    }
    
    modification = gesture_modifications.get(gesture_name, {})
    
    # Generate multiple samples with variations
    for i in range(num_samples):
        # Start with base landmarks
        sample = base_landmarks.copy()
        
        # Add random noise for natural variation
        noise = np.random.normal(0, 0.02, sample.shape)
        sample = sample + noise
        
        # Clamp to valid range [0, 1]
        sample = np.clip(sample, 0, 1)
        
        # Apply gesture-specific modifications
        if 'position' in modification:
            sample += np.array(modification['position'])
        
        if 'thumb_up' in modification and modification['thumb_up']:
            sample[1:5, 1] -= 0.2  # Thumb points up
        
        if 'fingers_together' in modification and modification['fingers_together']:
            sample[5:, 0] += np.linspace(0, -0.05, 16)  # Fingers closer
        
        if 'fingers_spread' in modification and modification['fingers_spread']:
            sample[5:, 0] += np.linspace(0, 0.1, 16)  # Fingers spread
        
        if 'fingers_up' in modification and modification['fingers_up']:
            sample[5:, 1] -= 0.3  # Fingers pointing up
        
        # Add temporal variation (simulate motion)
        motion_offset = np.sin(i / num_samples * np.pi) * 0.05
        sample[1:, 0] += motion_offset  # Slight horizontal motion
        
        landmarks_list.append(sample)
    
    return np.array(landmarks_list)

def save_gesture_dataset(gesture_name, landmarks):
    """Save gesture dataset to numpy file"""
    gesture_dir = 'gestures'
    os.makedirs(gesture_dir, exist_ok=True)
    
    # Save raw landmarks
    filepath = os.path.join(gesture_dir, f"{gesture_name}.npy")
    np.save(filepath, landmarks)
    
    # Save preprocessed landmarks
    preprocessed = preprocess_landmarks(landmarks)
    preprocessed_filepath = os.path.join(gesture_dir, f"preprocessed_{gesture_name}.npy")
    np.save(preprocessed_filepath, preprocessed)
    
    return filepath, preprocessed_filepath

def preprocess_landmarks(landmarks):
    """Normalize landmarks for training"""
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
    
    print("\n" + "="*70)
    print("SYNTHETIC ASL GESTURE DATABASE GENERATOR")
    print("="*70)
    print(f"Creating synthetic training data for {len(NEW_GESTURES)} new gestures...")
    print(f"Each gesture: 50 synthetic samples")
    print(f"Total synthetic samples: {len(NEW_GESTURES) * 50}")
    print("="*70 + "\n")
    
    saved_count = 0
    existing_count = 0
    
    for gesture_name in sorted(NEW_GESTURES.keys()):
        preprocessed_path = os.path.join(gesture_dir, f"preprocessed_{gesture_name}.npy")
        
        # Check if gesture already exists
        if os.path.exists(preprocessed_path):
            print(f"⊘ Skipping '{gesture_name}' - already exists")
            existing_count += 1
            continue
        
        # Generate synthetic landmarks
        print(f"Generating synthetic data for '{gesture_name}'...", end=" ")
        landmarks = generate_synthetic_landmark(gesture_name, num_samples=50)
        
        # Save the gesture
        filepath, preprocessed_filepath = save_gesture_dataset(gesture_name, landmarks)
        print(f"✓ Saved")
        saved_count += 1
    
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print(f"New gestures added: {saved_count}")
    print(f"Existing gestures skipped: {existing_count}")
    print(f"Total gestures in database: {len(NEW_GESTURES) + 7}")  # 7 existing
    print("="*70)
    print("\n✓ Synthetic gesture database created successfully!")
    print("Run 'python app.py' to train the model with all gestures\n")

if __name__ == "__main__":
    main()
