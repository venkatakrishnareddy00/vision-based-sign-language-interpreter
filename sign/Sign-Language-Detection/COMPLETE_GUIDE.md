# Sign Language Detection System - Complete Guide

## 🎯 Overview
This is an advanced real-time sign language detection system that:
- ✅ Captures hand gestures using your webcam
- ✅ Recognizes gestures using Machine Learning (k-NN classifier)
- ✅ Converts recognized gestures to speech using text-to-speech
- ✅ Provides a web-based interface for easy access
- ✅ Supports 20+ ASL (American Sign Language) gestures

## 📋 System Requirements
- Python 3.7+
- Webcam with good lighting
- 4GB RAM minimum
- Internet connection (for initial downloads)

## 🚀 Quick Start

### Step 1: Install Dependencies
```powershell
cd "C:\Users\NAIKI SAIKUMAR\OneDrive\Desktop\sign\Sign-Language-Detection\Sign-Language-Detection"
pip install -r requirements.txt
```

### Step 2: Capture New Gestures (Optional but Recommended)
To train the model with your own gestures:
```powershell
python generate_gestures.py
```

**Instructions during capture:**
- Press `SPACE` to start/stop capturing samples
- Press `ESC` to skip a gesture
- Capture 30 samples per gesture for best results
- Ensure good lighting and clear hand visibility

### Step 3: Run the Application
```powershell
python app.py
```

### Step 4: Access the Web Interface
Open your browser and go to:
```
http://localhost:5000
```

## 📊 Supported Gestures
The system currently recognizes:
1. Hello
2. Goodbye
3. Thank You
4. Yes
5. No
6. Help
7. Love
8. Good
9. Bad
10. Stop
11. Go
12. Water
13. Food
14. Sleep
15. Happy
16. Sad
17. Ok
18. Peace
19. Please be quiet
20. And more...

## 🔧 Project Structure
```
Sign-Language-Detection/
├── app.py                 # Main Flask application
├── generate_gestures.py   # Tool to capture new gestures
├── preprocessing.py       # Data preprocessing utilities
├── requirements.txt       # Project dependencies
├── gestures/             # Gesture data directory
│   ├── Hello.npy        # Raw gesture samples
│   ├── preprocessed_Hello.npy  # Preprocessed data
│   └── ...
├── templates/
│   └── index.html       # Web interface
└── static/
    └── styles.css       # Web interface styling
```

## 📦 Requirements
```
numpy              - Numerical computing
mediapipe==0.10.9  - Hand detection
scikit-learn       - Machine learning (KNN classifier)
pyttsx3            - Text-to-speech conversion
flask              - Web framework
opencv-python      - Computer vision
```

## 💡 Features

### Real-time Recognition
- Detects hand landmarks using MediaPipe
- Normalizes landmarks for consistent recognition
- Uses k-Nearest Neighbors (k-NN) for classification

### Text-to-Speech
- Converts recognized gestures to spoken words
- Configurable speech rate and volume
- Prevents repetitive speech for same gesture
- Background thread for smooth operation

### Web Interface
- Live video feed display
- Real-time gesture recognition display
- Confidence scores for predictions
- Mobile-responsive design

## 🎓 How It Works

### 1. Hand Detection
The system uses MediaPipe to detect hand landmarks (21 key points per hand).

### 2. Data Preprocessing
- Normalizes landmarks by centering and scaling
- Flattens 3D coordinates to 1D vectors for ML

### 3. Model Training
- Trains a k-NN classifier on preprocessed gesture data
- Uses k=5 neighbors for better accuracy with more data
- Iterative training as you add more gestures

### 4. Gesture Recognition
- Processes video frames in real-time
- Detects hands and extracts landmarks
- Predicts gesture using trained model
- Converts predictions to speech

## 🛠️ Troubleshooting

### Issue: "No module named 'mediapipe'"
**Solution:**
```powershell
pip uninstall mediapipe -y
pip install mediapipe==0.10.9
```

### Issue: Webcam not working
**Solution:**
- Check if another application is using the webcam
- Grant permission to Python in Windows settings
- Try a different camera if available

### Issue: Poor gesture recognition
**Solution:**
- Ensure good lighting conditions
- Capture more samples per gesture (30+ samples)
- Keep hand steady when showing gesture
- Adjust camera angle for better hand visibility

### Issue: Text-to-speech not working
**Solution:**
- Install text-to-speech engine:
  ```powershell
  pip install pyttsx3
  ```
- Check system volume settings
- Ensure audio is not muted

## 📈 Improving Accuracy

1. **Capture More Data**
   ```powershell
   python generate_gestures.py
   ```

2. **Better Lighting**
   - Use well-lit environment
   - Avoid shadows on hands

3. **Consistent Gesture Performance**
   - Perform gestures consistently
   - Keep hand at similar distance from camera

4. **Adjust Model Parameters**
   Edit `app.py` and modify:
   ```python
   knn = KNeighborsClassifier(n_neighbors=5)  # Try different k values
   ```

## 🔐 Performance Tips

- Close unnecessary applications for better performance
- Use a wired camera for more stable connection
- Run in well-lit environment
- Keep gesture duration consistent (2-3 seconds)

## 📝 Adding New Gestures

1. Run the gesture capture tool:
   ```powershell
   python generate_gestures.py
   ```

2. Select the new gesture name
3. Capture 30 samples of the gesture
4. Restart the application

The model will automatically retrain with the new data!

## 🤝 Contributing

To improve this project:
1. Capture better quality gesture samples
2. Experiment with different ML models
3. Improve the web interface
4. Add new gesture support

## 📚 Resources

- [MediaPipe Documentation](https://developers.google.com/mediapipe)
- [Scikit-learn KNN Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsClassifier.html)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Try running with debugging enabled
4. Check system permissions for camera access

## 📄 License

This project is open source and available for educational purposes.

---

**Happy Gesture Recognition! 🎉**
