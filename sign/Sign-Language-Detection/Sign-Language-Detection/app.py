import numpy as np
import cv2
import mediapipe as mp
import os
import pickle
from sklearn.neighbors import KNeighborsClassifier
# Optional TensorFlow model support
try:
    import tensorflow as tf
except Exception:
    tf = None
from gtts import gTTS
from playsound import playsound
from flask import Flask, render_template, Response, jsonify
import threading
import queue
import time
import tempfile

app = Flask(__name__)

# Initialize MediaPipe Hands
# Your mediapipe build may not expose mp.solutions. Prefer the official hands module if available.
import mediapipe as mp

mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)


# Audio settings for gTTS
AUDIO_LANGUAGE = 'en'  # Language for text-to-speech
AUDIO_SPEED = False    # Normal speed (True for slow)
AUDIO_CACHE_DIR = 'audio_cache'  # Directory to cache generated audio files

# Create audio cache directory if it doesn't exist
if not os.path.exists(AUDIO_CACHE_DIR):
    os.makedirs(AUDIO_CACHE_DIR)

# Predefined gesture list for pre-generating audio files
GESTURE_LIST = [
    'Hello', 'Goodbye', 'Thank You', 'Yes', 'No', 'Help', 'Love', 'Good', 'Bad',
    'Stop', 'Go', 'Water', 'Food', 'Sleep', 'Happy', 'Sad', 'I Love You', 'Sorry',
    'Ok', 'Peace', 'Please be quiet', 'Family', 'Friend', 'Cold', 'Hot', 'Warm',
    'Big', 'Small', 'Tall', 'Short', 'Fast', 'Slow', 'Work', 'School', 'Home',
    'House', 'Book', 'Read', 'Write', 'Doctor', 'Hospital', 'Eat', 'Drink',
    'Coffee', 'Money', 'Mother', 'Father', 'Sister', 'Brother', 'Run', 'Walk',
    'Sit', 'Stand', 'Count', 'Angry', 'Tired', 'Wake up', 'Please', 'Hate', 'Like'
]

def pre_generate_audio():
    """Pre-generate audio files for all gestures to improve performance"""
    print("🎵 Pre-generating audio files for all gestures...")
    generated_count = 0

    for gesture in GESTURE_LIST:
        audio_file = os.path.join(AUDIO_CACHE_DIR, f"{gesture.replace(' ', '_')}.mp3")
        if not os.path.exists(audio_file):
            try:
                tts = gTTS(text=gesture, lang=AUDIO_LANGUAGE, slow=AUDIO_SPEED)
                tts.save(audio_file)
                generated_count += 1
                print(f"  ✓ Generated: {gesture}")
            except Exception as e:
                print(f"  ✗ Failed to generate audio for {gesture}: {e}")
        else:
            print(f"  ✓ Already exists: {gesture}")

    print(f"🎵 Audio pre-generation complete! Generated {generated_count} new audio files.")
    return generated_count

speech_queue = queue.Queue()
running = True
is_speaking = False  # Flag to check if audio is playing
speech_lock = threading.Lock()  # Lock for audio playback
last_spoken = {}  # Track last spoken gesture to avoid repetition
current_gesture = None  # Last recognized gesture (for UI)
current_gesture_lock = threading.Lock()
last_audio_time = {}  # Track when audio was last queued for each gesture (allow replay every 1 sec)

def speech_thread():
    """Background thread for text-to-speech conversion using gTTS"""
    global is_speaking
    while running:
        try:
            gesture = speech_queue.get(timeout=1)
            # Avoid speaking the same gesture too quickly
            current_time = time.time()
            if gesture not in last_spoken or (current_time - last_spoken[gesture]) > 2.0:
                with speech_lock:
                    if not is_speaking:
                        is_speaking = True
                        try:
                            # Generate audio file path (replace spaces with underscores)
                            safe_gesture_name = gesture.replace(' ', '_').replace('/', '_')
                            audio_file = os.path.join(AUDIO_CACHE_DIR, f"{safe_gesture_name}.mp3")

                            # Check if audio file already exists (cache)
                            if not os.path.exists(audio_file):
                                # Generate new audio file using gTTS
                                print(f"🎵 Generating audio for: {gesture}")
                                tts = gTTS(text=gesture, lang=AUDIO_LANGUAGE, slow=AUDIO_SPEED)
                                tts.save(audio_file)
                                print(f"✓ Audio generated for: {gesture}")
                            else:
                                print(f"🔊 Playing cached audio for: {gesture}")

                            # Play the audio file
                            playsound(audio_file, block=True)
                            last_spoken[gesture] = current_time
                            print(f"🎧 Audio played for: {gesture}")

                        except Exception as e:
                            print(f"❌ Error generating/playing audio for {gesture}: {e}")
                            # Fallback: try to generate a simpler version
                            try:
                                fallback_text = gesture.split()[0] if ' ' in gesture else gesture
                                print(f"🔄 Trying fallback audio for: {fallback_text}")
                                fallback_file = os.path.join(AUDIO_CACHE_DIR, f"{fallback_text}.mp3")
                                if not os.path.exists(fallback_file):
                                    tts = gTTS(text=fallback_text, lang=AUDIO_LANGUAGE, slow=AUDIO_SPEED)
                                    tts.save(fallback_file)
                                playsound(fallback_file, block=True)
                                last_spoken[gesture] = current_time
                            except Exception as e2:
                                print(f"❌ Fallback audio also failed: {e2}")
                        finally:
                            is_speaking = False
        except queue.Empty:
            continue

# Load preprocessed data
def load_gesture_data(gesture_dir):
    """Load all gesture data from preprocessed files"""
    X = []
    y = []
    gesture_count = {}
    
    for gesture_file in os.listdir(gesture_dir):
        if gesture_file.startswith('preprocessed_') and gesture_file.endswith('.npy'):
            gesture_name = gesture_file.replace('preprocessed_', '').replace('.npy', '')
            try:
                landmarks = np.load(os.path.join(gesture_dir, gesture_file))
                for landmark in landmarks:
                    X.append(landmark.flatten())  # Flatten each sample
                    y.append(gesture_name)
                
                gesture_count[gesture_name] = len(landmarks)
            except Exception as e:
                print(f"Error loading {gesture_file}: {e}")
    
    print(f"\n{'='*50}")
    print(f"Dataset loaded successfully!")
    print(f"{'='*50}")
    print(f"Total gestures: {len(gesture_count)}")
    for gesture, count in sorted(gesture_count.items()):
        print(f"  - {gesture}: {count} samples")
    print(f"Total training samples: {len(y)}")
    print(f"{'='*50}\n")
    
    return np.array(X), np.array(y) if X else (np.array([]), np.array([]))

# Train or load k-NN model
MODEL_PATH = 'model.pkl'
gesture_dir = 'gestures'
print("Loading gesture data and preparing model...")

# Try to load deep learning model if available
DL_MODEL_PATH = 'model_dl.h5'
DL_META_PATH = 'model_metadata.json'
dl_model = None
dl_classes = None
if tf is not None and os.path.exists(DL_MODEL_PATH) and os.path.exists(DL_META_PATH):
    try:
        dl_model = tf.keras.models.load_model(DL_MODEL_PATH)
        import json
        with open(DL_META_PATH, 'r') as mf:
            meta = json.load(mf)
            dl_classes = meta.get('classes')
        print(f"✓ Loaded TensorFlow model from {DL_MODEL_PATH} with {len(dl_classes)} classes")
    except Exception as e:
        print(f"Failed to load TensorFlow model: {e}")
        dl_model = None

# If a saved model exists, load it to speed up startup
if os.path.exists(MODEL_PATH):
    try:
        with open(MODEL_PATH, 'rb') as f:
            knn = pickle.load(f)
        print(f"✓ Loaded trained model from {MODEL_PATH}\n")
    except Exception as e:
        print(f"Error loading model.pkl: {e}\nFalling back to training from data.")
        knn = None
else:
    knn = None

# If model not loaded, train from preprocessed files
if knn is None:
    X, y = load_gesture_data(gesture_dir)
    if len(X) > 0:
        knn = KNeighborsClassifier(n_neighbors=3, weights='distance', metric='cosine')
        knn.fit(X, y)
        # Save trained model for faster restarts
        try:
            with open(MODEL_PATH, 'wb') as f:
                pickle.dump(knn, f)
            print(f"✓ Model trained and saved to {MODEL_PATH}!\n")
        except Exception as e:
            print(f"Warning: failed to save model: {e}\n")
    else:
        print("✗ No training data found. Please capture gestures first using generate_gestures.py\n")
        knn = None

# Pre-generate audio files for all gestures
pre_generate_audio()
print()

# Function for normalization
def normalize_landmarks(landmarks):
    mean = np.mean(landmarks, axis=0)
    landmarks_centered = landmarks - mean
    std_dev = np.std(landmarks_centered)
    landmarks_normalized = landmarks_centered / std_dev if std_dev > 0 else landmarks_centered
    return landmarks_normalized.flatten()  # Ensure it’s 1D

# Function for gesture recognition

def recognize_gesture(frame):
    if hands is None:
        print("MediaPipe Hands not initialized")
        return None, 0.0
    """Recognize gesture from video frame"""
    if knn is None and dl_model is None:
        return None
    
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

# Process the frame using MediaPipe
    result = hands.process(frame_rgb)

    print("Frame processed")
    if result.multi_hand_landmarks:
        print("Hand Detected")
    else:
        print("No Hand Detected")

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp.solutions.drawing_utils.draw_landmarks(
    frame,
    hand_landmarks,
    mp.solutions.hands.HAND_CONNECTIONS
) 
            landmarks = np.array([(landmark.x, landmark.y, landmark.z) 
                                 for landmark in hand_landmarks.landmark])
            landmarks_normalized = normalize_landmarks(landmarks).reshape(1, -1)
            # Prefer deep learning model if available
            if dl_model is not None and dl_classes is not None:
                try:
                    probs = dl_model.predict(landmarks_normalized)
                    idx = int(np.argmax(probs, axis=1)[0])
                    predicted_gesture = dl_classes[idx]
                    confidence = float(np.max(probs))
                    return predicted_gesture, confidence
                except Exception as e:
                    # fallback to KNN on failure
                    print('DL model prediction failed, falling back to KNN:', e)

            if knn is not None:
                predicted_gesture = knn.predict(landmarks_normalized)[0]
                print("Prediction:", predicted_gesture)
                try:
                    confidence = knn.predict_proba(landmarks_normalized).max()
                except Exception:
                    confidence = 0.0
                return predicted_gesture, confidence

    return None, 0.0

# Video capture generator
def generate_frames():
    """Generate video frames with gesture recognition"""
    cap = cv2.VideoCapture(0)  # Windows
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    if not cap.isOpened():
        print("Camera not opened")
    else:
        print("Camera opened successfully")
    global current_gesture, last_audio_time
    
    while True:
        success, frame = cap.read()
        if not success or frame is None:
            print("Failed to read frame")
            continue
        if not success:
            break

        # Flip frame for selfie view
        frame = cv2.flip(frame, 1)
        try:
            result = recognize_gesture(frame)
        except Exception as e:
            print("Recognition Error:", e)
            result = (None, 0.0)
        
        if result[0] is not None:
            recognized_gesture, confidence = result
            cv2.putText(frame, f"Gesture: {recognized_gesture}", (30, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, f"Confidence: {confidence:.2f}", (30, 100), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

            # Queue audio for EVERY detected gesture if:
            # 1. Confidence is above threshold
            # 2. At least 1 second has passed since last audio for this gesture
            # This allows continuous audio while holding a gesture
            current_time = time.time()
            if confidence > 0.15:
                if (recognized_gesture not in last_audio_time or 
                    (current_time - last_audio_time[recognized_gesture]) >= 1.0):
                    # Put gesture into speech queue - background thread will play audio
                    speech_queue.put(recognized_gesture)
                    last_audio_time[recognized_gesture] = current_time
                    with current_gesture_lock:
                        current_gesture = recognized_gesture
        else:
            with current_gesture_lock:
                current_gesture = None
            cv2.putText(frame, "No gesture detected", (30, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        # Encode the frame in JPEG format
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            print("JPEG encoding failed")
            continue

        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

    cap.release()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/recognized_gesture')
def recognized_gesture():
    # Return the last recognized gesture (use current_gesture set by generator)
    with current_gesture_lock:
        gesture = current_gesture
    return jsonify({'gesture': gesture})

if __name__ == "__main__":
    threading.Thread(target=speech_thread, daemon=True).start()
    try:
        app.run(
            host="0.0.0.0",
            port=5000,
            debug=False,
            threaded=True,
            use_reloader=False
        )
    except KeyboardInterrupt:
        running = False
