# 🔊 Audio Configuration Guide - ASL Recognition

## **How Audio Works**

When you show a gesture:

```
1. Hand detected by MediaPipe
   ↓
2. Landmarks extracted (21 points per hand)
   ↓
3. Model predicts gesture name + confidence score
   ↓
4. If confidence > 0.15 → Gesture name added to audio queue
   ↓
5. Background speech thread picks up gesture
   ↓
6. pyttsx3 plays audio: "Hello", "Father", "Sister", etc.
   ↓
7. Display updates on web interface
```

---

## **Current Settings**

```python
# Speech Settings in app.py:
engine.setProperty('rate', 150)        # Speech speed: 150 words/min
engine.setProperty('volume', 1.0)      # Volume: maximum (100%)

# Recognition Threshold:
if confidence > 0.15:                  # Audio triggers at 15%+ confidence
    speech_queue.put(gesture_name)
```

---

## **Adjust Audio Settings**

### Speed (Rate)
```python
engine.setProperty('rate', 150)  # Current: 150 wpm
```

**Options:**
- `80-100`: Very slow (clear pronunciation)
- `120-150`: Normal (recommended)
- `180-220`: Fast
- `250+`: Very fast (hard to understand)

**To change:**
Find this line in `app.py` (around line 21):
```python
engine.setProperty('rate', 150)
```
Change `150` to your desired speed (e.g., `120` for slower).

### Volume
```python
engine.setProperty('volume', 1.0)  # Current: 100% (maximum)
```

**Options:**
- `0.0`: Mute (silent)
- `0.5`: 50% volume
- `1.0`: 100% volume (loudest)

**To change:**
Find this line in `app.py` (around line 22):
```python
engine.setProperty('volume', 1.0)
```
Change `1.0` to your desired level (e.g., `0.8` for 80% volume).

### Confidence Threshold
```python
if recognized_gesture != last_gesture and confidence > 0.15:
```

**Current:** `0.15` (15% confidence triggers audio)

**Options:**
- `0.05`: Very lenient (audio for weak gestures)
- `0.15`: Current (balanced)
- `0.3`: Strict (only strong matches)
- `0.5`: Very strict (only very confident matches)

**Why different thresholds?**
- **Lower (0.05):** More audio, but some false positives
- **Higher (0.5):** Less audio, but only very sure matches

**To change:**
Find this line in `app.py` (around line 178):
```python
if recognized_gesture != last_gesture and confidence > 0.15:
```
Change `0.15` to your desired threshold (e.g., `0.1` for more lenient).

---

## **Audio Not Playing? Troubleshoot**

### ✓ Check 1: System Volume
Make sure your **Windows volume** is not muted:
- Click speaker icon in taskbar
- Check volume slider is not at 0

### ✓ Check 2: pyttsx3 is Installed
```powershell
python -c "import pyttsx3; print('pyttsx3 OK')"
```

If error, install:
```powershell
pip install pyttsx3
```

### ✓ Check 3: Audio Queue is Working
Add this to test (temporary):
```python
# In app.py, in generate_frames(), after speech_queue.put():
print(f"Audio queued: {recognized_gesture}")
```

Then run and watch terminal for print messages.

### ✓ Check 4: Speech Engine Working
Test with Python directly:
```python
import pyttsx3
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)
engine.say("Hello")
engine.runAndWait()
print("Audio played!")
```

If you hear audio, then pyttsx3 is working. If not:
- Check Windows audio output device
- Try different voice (see section below)

---

## **Change Voice (If Available)**

By default, uses system default voice. To list and select specific voice:

```python
import pyttsx3
engine = pyttsx3.init()

# List all available voices
voices = engine.getProperty('voices')
for i, voice in enumerate(voices):
    print(f"{i}: {voice.name} - {voice.languages}")

# Select voice by index (e.g., voice 0)
engine.setProperty('voice', voices[0].id)
engine.say("Hello")
engine.runAndWait()
```

---

## **Audio Queue Details**

```
speech_queue.Queue()  ← Stores gesture names to be spoken
    ↓
speech_thread()       ← Background thread reading from queue
    ↓
pyttsx3.say()         ← Actually plays the audio
```

**Features:**
- ✓ **Non-blocking:** Audio plays in background, doesn't slow down recognition
- ✓ **Queue system:** Multiple gestures can queue up
- ✓ **Repeat protection:** Won't repeat same gesture for 2+ seconds
- ✓ **Thread-safe:** Uses locks to prevent conflicts

---

## **Repeat Prevention**

```python
# In speech_thread():
if gesture not in last_spoken or (current_time - last_spoken[gesture]) > 2.0:
    engine.say(gesture)
```

**What this means:**
- If you show "Hello" multiple times, audio plays ONCE
- If you show "Hello" again after 2+ seconds, audio plays AGAIN
- Prevents repetitive audio spam

**To change 2-second delay:**
Find this line in `app.py` (around line 40):
```python
if gesture not in last_spoken or (current_time - last_spoken[gesture]) > 2.0:
```
Change `2.0` to your desired delay (e.g., `1.0` for 1 second, `5.0` for 5 seconds).

---

## **Full Audio Flow Example**

```
User shows "Father" gesture:
├─ MediaPipe detects hand ✓
├─ Model predicts: "Father" (confidence 0.82) ✓
├─ Confidence > 0.15? YES ✓
├─ Different from last gesture? YES ✓
├─ Add to speech_queue: "Father" ✓
│
└─ Background thread picks up:
   ├─ Was "Father" spoken in last 2 sec? NO
   ├─ Lock speech engine
   ├─ engine.say("Father")
   ├─ engine.runAndWait()  ← AUDIO PLAYS HERE
   ├─ Unlock speech engine
   └─ Record: last_spoken["Father"] = current_time

Web interface updates:
├─ /recognized_gesture endpoint returns: {"gesture": "Father"}
├─ JavaScript receives: "Father"
├─ Update gesture-name text: "Father"
├─ Update gesture-emoji: "👨"
└─ Display in UI

Result: ✓ Gesture name displayed + audio spoken
```

---

## **Testing Audio**

Run the app and test:

```powershell
cd "C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection"
python app.py
```

Then:
1. Open http://localhost:5000
2. Show a gesture to camera
3. You should hear the gesture name spoken
4. Check terminal for "Audio queued: ..." message

---

## **Audio Settings Summary**

| Setting | Current | Range | Effect |
|---------|---------|-------|--------|
| **rate** | 150 | 80-250 | Speech speed (wpm) |
| **volume** | 1.0 | 0.0-1.0 | Loudness |
| **threshold** | 0.15 | 0.05-0.5 | Confidence required |
| **repeat delay** | 2.0 sec | 0.5-10 sec | Min time before same gesture audio repeats |

---

## **If Audio Still Not Working**

Try this diagnostic script:

```python
# save as test_audio.py
import pyttsx3
import sys

print("Testing pyttsx3 audio...")
try:
    engine = pyttsx3.init()
    print(f"✓ Engine initialized")
    
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)
    print(f"✓ Properties set")
    
    voices = engine.getProperty('voices')
    print(f"✓ Found {len(voices)} voice(s)")
    
    engine.say("Test audio. If you hear this, audio is working.")
    engine.runAndWait()
    print(f"✓ Audio completed")
    
except Exception as e:
    print(f"✗ Error: {e}")
    sys.exit(1)

print("\n✅ Audio system is working!")
```

Run it:
```powershell
python test_audio.py
```

---

**Summary:** Audio is fully integrated. Just show a gesture and you'll hear it! 🔊

Adjust settings above if you want different speed/volume/sensitivity.
