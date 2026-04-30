from scapy.all import sniff
import numpy as np
from ensemble import ensemble_predict
from data_preprocessing import X_test

# Number of features model expects
feature_size = X_test.shape[1]

def extract_features(packet):
    features = []

    # Simple features from packet
    features.append(len(packet))  # packet size
    features.append(packet.time % 1)  # time feature

    # Fill remaining features with zeros
    while len(features) < feature_size:
        features.append(0)

    return np.array(features[:feature_size])

def process_packet(packet):
    features = extract_features(packet)
    features = features.reshape(1, -1)

    prediction = ensemble_predict(features)

    if prediction == 1:
        print("ALERT: Attack Detected!")
    else:
        print("Normal Traffic")

print("Starting Real-Time IDS... Press Ctrl+C to stop")
sniff(prn=process_packet, count=20)