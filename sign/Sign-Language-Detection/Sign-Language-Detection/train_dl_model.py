import os
import numpy as np
import json

# TensorFlow is optional on the developer machine. Provide a helpful message if missing.
try:
    import tensorflow as tf
    from tensorflow.keras import layers, models
except Exception:
    tf = None
    layers = None
    models = None

def load_preprocessed_features(gesture_dir='gestures'):
    X = []
    y = []
    for f in os.listdir(gesture_dir):
        if f.startswith('preprocessed_') and f.endswith('.npy'):
            label = f.replace('preprocessed_', '').replace('.npy', '')
            arr = np.load(os.path.join(gesture_dir, f))
            if arr.size == 0:
                continue
            X.extend([sample.flatten() for sample in arr])
            y.extend([label] * len(arr))
    return np.array(X), np.array(y)

def build_mlp(input_dim, num_classes):
    model = models.Sequential([
        layers.Input(shape=(input_dim,)),
        layers.Dense(128, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.25),
        layers.Dense(64, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.2),
        layers.Dense(num_classes, activation='softmax')
    ])
    model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    return model

def main():
    if tf is None:
        print('TensorFlow is not installed in this environment. To train the deep learning model,')
        print('install TensorFlow (e.g., `pip install tensorflow`) and re-run this script.')
        return

    print('Loading preprocessed gesture data...')
    X, y = load_preprocessed_features()
    if len(X) == 0:
        print('No preprocessed data found in gestures/. Run preprocessing first.')
        return

    # Encode class names
    classes = sorted(list(set(y)))
    class_to_idx = {c: i for i, c in enumerate(classes)}
    y_idx = np.array([class_to_idx[c] for c in y])

    input_dim = X.shape[1]
    num_classes = len(classes)

    print(f'Found {len(X)} samples, {num_classes} classes, feature dim {input_dim}')

    # Shuffle
    idx = np.arange(len(X))
    np.random.shuffle(idx)
    X = X[idx]
    y_idx = y_idx[idx]

    # Simple train/val split
    split = int(len(X) * 0.9)
    X_train, X_val = X[:split], X[split:]
    y_train, y_val = y_idx[:split], y_idx[split:]

    model = build_mlp(input_dim, num_classes)
    print(model.summary())

    # Train briefly (adjust epochs as needed)
    model.fit(X_train, y_train, validation_data=(X_val, y_val), epochs=10, batch_size=256)

    # Save model and metadata
    model_path = 'model_dl.h5'
    meta_path = 'model_metadata.json'
    model.save(model_path)
    print(f'Model saved to {model_path}')

    with open(meta_path, 'w') as f:
        json.dump({'classes': classes}, f)
    print(f'Metadata saved to {meta_path}')

if __name__ == '__main__':
    main()
