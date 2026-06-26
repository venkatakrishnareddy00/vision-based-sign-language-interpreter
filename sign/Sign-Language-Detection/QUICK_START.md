# Commands to Run Sign Language Detection Project

## STEP 1: Navigate to Project Directory
```powershell
cd "C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection"
```

## STEP 2: Install All Dependencies (First Time Only)
```powershell
pip install -r requirements.txt
```

Or install specific versions:
```powershell
pip install numpy opencv-python mediapipe==0.10.9 scikit-learn pyttsx3 flask
```

## STEP 3: OPTION A - Capture New Gesture Samples (Recommended)
To train the model with your own gestures for better accuracy:

```powershell
python generate_gestures.py
```

**During the capture process:**
- Press `SPACE` to start capturing gesture samples
- Press `SPACE` again to stop capturing
- Press `ESC` to skip that gesture
- Aim to capture 30 samples per gesture

**Gestures to capture (press SPACE to toggle capture):**
- Hello, Goodbye, Thank You, Yes, No
- Help, Love, Good, Bad, Stop
- Go, Water, Food, Sleep, Happy
- Sad, Ok, Peace, Please be quiet, and more!

## STEP 4: OPTION B - Run with Existing Data (Skip capture step above)
If you don't want to capture new gestures, just run:

```powershell
python app.py
```

## STEP 5: Access the Web Interface
Once the app is running, open your browser and go to:
```
http://localhost:5000
```

You should see:
- Live video feed from your webcam
- Recognized gestures in real-time
- Confidence scores for predictions
- Spoken audio output of detected gestures

---

## 🎯 Complete Workflow (Recommended)

### First Time Setup:
```powershell
# 1. Navigate to project
cd "C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection"

# 2. Install dependencies
pip install -r requirements.txt

# 3. Capture new gesture samples (optional but recommended)
python generate_gestures.py

# 4. Run the application
python app.py
```

### Subsequent Runs:
```powershell
cd "C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection"
python app.py
```

---

## 📊 Features of Updated System

✅ **20+ Sign Language Gestures** - Extended gesture database
✅ **Text-to-Audio Conversion** - Automatic speech for recognized gestures
✅ **Real-time Recognition** - Live video processing
✅ **Confidence Scores** - Displays prediction confidence
✅ **Better UI** - Modern web interface with gradient design
✅ **Improved Audio** - Better speech quality and speed control
✅ **Data Logging** - Shows training data statistics on startup

---

## 🔧 Troubleshooting Quick Tips

| Issue | Solution |
|-------|----------|
| ModuleNotFoundError | Run: `pip install -r requirements.txt` |
| Webcam not working | Check permissions, close other camera apps |
| No speech output | Check system volume, try: `pip install --upgrade pyttsx3` |
| Poor recognition | Run `generate_gestures.py` to capture more data |
| MediaPipe errors | Run: `pip uninstall mediapipe && pip install mediapipe==0.10.9` |

---

## 💡 Performance Tips

- Use good lighting (natural light is best)
- Keep your hand clearly visible in the camera
- Perform gestures smoothly and consistently
- Keep your camera steady (use a tripod if possible)
- Close unnecessary applications for better performance
- Ensure your internet is stable for initial model downloads

---

**All set! Run the commands and enjoy gesture recognition! 🎉**
