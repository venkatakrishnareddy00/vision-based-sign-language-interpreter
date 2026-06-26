import os
import numpy as npz
import pickle
from sklearn.neighbors import KNeighborsClassifier


def load_preprocessed(gesture_dir='gestures'):
    X = []
    y = []
    counts = {}
    for f in os.listdir(gesture_dir):
        if f.startswith('preprocessed_') and f.endswith('.npy'):
            name = f.replace('preprocessed_', '').replace('.npy', '')
            arr = np.load(os.path.join(gesture_dir, f))
            if arr.size == 0:
                continue
            X.extend([sample.flatten() for sample in arr])
            y.extend([name] * len(arr))
            counts[name] = len(arr)
    return np.array(X), np.array(y), counts


def balance_upsample(X, y, counts, target=None, random_state=42):
    # Upsample minority classes to match target (max count) by sampling with replacement
    rng = np.random.default_rng(random_state)
    labels = np.unique(y)
    if target is None:
        target = max(counts.values())
    X_bal = []
    y_bal = []
    for label in labels:
        idx = np.where(y == label)[0]
        if len(idx) == 0:
            continue
        reps = target // len(idx)
        rem = target % len(idx)
        samples = list(X[idx]) * reps
        if rem > 0:
            choice_idx = rng.choice(idx, size=rem, replace=True)
            samples.extend(list(X[choice_idx]))
        X_bal.extend(samples)
        y_bal.extend([label] * target)
    return np.array(X_bal), np.array(y_bal)


def train_and_save(model_path='model.pkl', gesture_dir='gestures'):
    print('Loading preprocessed data...')
    X, y, counts = load_preprocessed(gesture_dir)
    if len(X) == 0:
        print('No preprocessed data found. Run preprocessing first.')
        return False
    print('Class counts:')
    for k, v in counts.items():
        print(f'  - {k}: {v}')
    target = max(counts.values())
    print(f'Balancing classes to {target} samples each (upsampling)...')
    X_bal, y_bal = balance_upsample(X, y, counts, target=target)
    print(f'Total samples after balancing: {len(y_bal)}')
    
    print('Training k-NN classifier (k=3, cosine, distance-weighted)...')
    knn = KNeighborsClassifier(n_neighbors=3, weights='distance', metric='cosine')
    knn.fit(X_bal, y_bal)
    try:
        with open(model_path, 'wb') as f:
            pickle.dump(knn, f)
        print(f'Model saved to {model_path}')
        return True
    except Exception as e:
        print('Failed to save model:', e)
        return False


if __name__ == '__main__':
    success = train_and_save()
    if not success:
        exit(1)
