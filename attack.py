import tensorflow as tf
import numpy as np
from train_model import nn
from data_preprocessing import X_test, y_test

def fgsm_attack(model, X, y, epsilon=0.02):
    X_tensor = tf.Variable(X, dtype=tf.float32)
    y = tf.convert_to_tensor(y, dtype=tf.float32)
    y = tf.reshape(y, (-1,1))   # IMPORTANT FIX

    with tf.GradientTape() as tape:
        prediction = model(X_tensor)
        loss = tf.keras.losses.binary_crossentropy(y, prediction)

    gradient = tape.gradient(loss, X_tensor)
    X_adv = X_tensor + epsilon * tf.sign(gradient)
    X_adv = tf.clip_by_value(X_adv, 0, 1)

    return X_adv.numpy()

X_test_adv = fgsm_attack(nn, X_test, y_test)

print("FGSM Attack Created")