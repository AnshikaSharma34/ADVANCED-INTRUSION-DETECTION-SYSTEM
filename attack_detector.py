import tensorflow as tf
import numpy as np
from attack import X_test_adv
from data_preprocessing import X_test

# Normal = 0, Attack = 1
X_attack_detector = np.vstack([X_test, X_test_adv])
y_attack_detector = np.hstack([np.zeros(len(X_test)), np.ones(len(X_test_adv))])

model_attack_detector = tf.keras.Sequential([
    tf.keras.layers.Dense(64, activation='relu', input_shape=(X_test.shape[1],)),
    tf.keras.layers.Dense(32, activation='relu'),
    tf.keras.layers.Dense(1, activation='sigmoid')
])

model_attack_detector.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model_attack_detector.fit(X_attack_detector, y_attack_detector, epochs=3)

print("Attack Detector Model Trained")