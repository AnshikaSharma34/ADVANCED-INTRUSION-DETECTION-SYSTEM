import numpy as np
import tensorflow as tf
from data_preprocessing import X_train, y_train
from attack import fgsm_attack
from train_model import nn

# Create adversarial training data from training set
X_train_adv = fgsm_attack(nn, X_train, y_train)

# Combine normal + attacked training data
X_combined = np.vstack([X_train, X_train_adv])
y_combined = np.hstack([y_train, y_train])

# Defense model
model_defense = tf.keras.Sequential([
    tf.keras.layers.Dense(128, activation='relu', input_shape=(X_train.shape[1],)),
    tf.keras.layers.Dense(64, activation='relu'),
    tf.keras.layers.Dense(1, activation='sigmoid')
])

model_defense.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model_defense.fit(X_combined, y_combined, epochs=3)

print("Defense Model Trained")