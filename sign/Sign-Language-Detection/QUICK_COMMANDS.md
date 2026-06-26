# 🚀 QUICK COMMANDS - Sign Language Detection System

## Start the System (Main Command)

```powershell
cd "C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection" && python app.py
```

Then open your browser to: **http://localhost:5000**

---

## Navigation Command

```powershell
cd "C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection"
```

---

## Install Dependencies (First Time Only)

```powershell
pip install -r requirements.txt
```

Or install specific versions:
```powershell
pip install numpy opencv-python mediapipe==0.10.9 scikit-learn pyttsx3 flask
```

---

## Add More Gestures with Real Hand Recording

```powershell
python generate_gestures.py
```

**Then:**
- Press `SPACE` to start/stop capturing
- Press `ESC` to skip
- Capture 30 samples per gesture

---

## Generate More Synthetic Gestures

```powershell
python generate_synthetic_gestures.py
```

---

## Run the Application

```powershell
python app.py
```

The app will:
- Load all 60 gestures (5,450 training samples)
- Train the k-NN model
- Start Flask web server
- Display: `Running on http://127.0.0.1:5000`

---

## System Information

**Current Status:**
- ✓ 60 Gestures trained
- ✓ 5,450 training samples
- ✓ Model ready
- ✓ Web interface active
- ✓ Text-to-audio enabled

**Web Access:**
```
http://localhost:5000
```

---

## Troubleshooting Commands

**Fix MediaPipe issues:**
```powershell
pip uninstall mediapipe -y
pip install mediapipe==0.10.9
```

**Check installed packages:**
```powershell
pip list
```

**Reinstall all dependencies:**
```powershell
pip install -r requirements.txt --force-reinstall
```

---

## File Locations

**Project root:**
```
C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection
```

**Main application:**
```
C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection\app.py
```

**Gesture data:**
```
C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection\gestures\
```

---

## One-Line Complete Setup (First Time)

```powershell
cd "C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection"; pip install -r requirements.txt; python generate_synthetic_gestures.py; python app.py
```

---

## Complete Feature List

✅ 60 American Sign Language gestures  
✅ Real-time hand gesture recognition  
✅ Automatic text-to-speech conversion  
✅ Web-based interface  
✅ Confidence scoring  
✅ 5,450 training samples  
✅ k-NN machine learning model  
✅ MediaPipe hand detection  
✅ Live video processing  
✅ Mobile responsive UI  

---

## Access Points

| Resource | Location |
|----------|----------|
| Web Interface | http://localhost:5000 |
| Video Feed | /video_feed |
| Gesture Data | /gestures folder |
| Settings | app.py |
| UI Design | static/styles.css |
| HTML Template | templates/index.html |

---

## Python Version Check

```powershell
python --version
```

(Should be 3.7 or higher)

---

## Port Change (if 5000 is busy)

Edit `app.py` and change:
```python
app.run(debug=True)
```

To:
```python
app.run(debug=True, port=8000)
```

Then access: `http://localhost:8000`

---

## Stop the Application

Press: **CTRL + C** in the terminal

---

## Performance Optimization

Close these for better performance:
- Other browser tabs
- Video apps
- Heavy applications
- File explorers

---

## Documentation Files

| File | Purpose |
|------|---------|
| FINAL_STATUS.md | Complete system status |
| ALL_60_GESTURES.md | All 60 gestures listed |
| COMPLETE_GUIDE.md | Detailed guide |
| QUICK_START.md | Quick start instructions |
| This file | Quick commands |

---

## 🎯 Most Used Commands

```powershell
# Navigate
cd "C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection"

# Run
python app.py

# Add new gestures
python generate_gestures.py

# Add synthetic data
python generate_synthetic_gestures.py
```

---

**Your system has 60 gestures with 5,450 training samples ready to use!**

🚀 **Ready to start? Run `python app.py` and open http://localhost:5000**

---

*Last Updated: February 19, 2026*
