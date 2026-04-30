# 🛡️ Advanced Intrusion Detection System (IDS)

> ML-Based IDS with Adversarial Robustness, Real-Time Monitoring & Auto-Improvement

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

---

## 📌 Project Overview

This is an advanced Intrusion Detection System (IDS) that uses Machine Learning to detect both **normal network attacks** and **sophisticated adversarial attacks** in real time.

The system:
- 🔍 **Detects** attacks using a weighted ensemble of 3 ML models
- ⚔️ **Generates** adversarial attacks using FGSM (Fast Gradient Sign Method)
- 🛡️ **Defends** itself by retraining on adversarial samples
- 📡 **Monitors** live network traffic 24/7 using Scapy
- 🔄 **Auto-improves** over time (autonomous learning loop — in progress)

---

## 🧠 Models Used

| Model | Accuracy | Role |
|-------|----------|------|
| Random Forest | ~98% | Stable baseline |
| XGBoost | ~98% | High-speed, handles imbalance |
| Neural Network (Defense) | ~98.62% | FGSM-hardened backbone |
| **Weighted Ensemble** | **Best** | Final prediction (20% RF + 40% XGB + 40% NN) |

---

## 🗂️ Project Structure

```
IDS_Project/
│
├── dataset/
│   ├── KDDTrain+.txt          # NSL-KDD Training data
│   └── KDDTest+.txt           # NSL-KDD Test data
│
├── data_preprocessing.py      # Load, encode, scale, feature select
├── train_model.py             # Train RF, XGBoost, Neural Network
├── attack.py                  # FGSM adversarial attack generation
├── defense.py                 # Adversarial defense retraining
├── attack_detector.py         # Dedicated adversarial detector model
├── ensemble.py                # Weighted ensemble prediction
├── real_time_ids.py           # Live packet sniffing + classification
├── test.py                    # Model evaluation
├── main.py                    # Run full pipeline
│
├── requirements.txt           # All dependencies
├── .gitignore                 # Files to ignore
└── README.md                  # This file
```

---

## ⚙️ System Architecture

```
Live Network
    │
    ▼
Packet Capture (Scapy + Npcap)
    │
    ▼
Feature Extraction
    │
    ▼
ML Models: RF + XGBoost + Defense NN
    │
    ▼
Weighted Ensemble
    │
    ▼
⚠️ ATTACK  /  ✅ NORMAL
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Advanced-IDS.git
cd Advanced-IDS
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

> ⚠️ On Windows, also install [Npcap](https://npcap.com/) for Scapy packet capture.

### 3. Dataset Setup

Download the **NSL-KDD dataset** and place files inside `dataset/` folder:
- `KDDTrain+.txt`
- `KDDTest+.txt`

Download from: [NSL-KDD Dataset](https://www.unb.ca/cic/datasets/nsl.html)

### 4. Run the Full Pipeline

```bash
python main.py
```

This will:
1. Preprocess data
2. Train all models
3. Generate FGSM attacks
4. Train defense model
5. Run ensemble
6. Start real-time IDS

### 5. Real-Time Monitoring Only

```bash
python real_time_ids.py
```

---

## 🔬 FGSM Adversarial Attack & Defense

### Attack
Using **Fast Gradient Sign Method (FGSM)** with ε = 0.02:
```
X_adv = X + ε × sign(∇X Loss(model, X, y))
```

### Defense
- Combine clean + adversarial samples
- Retrain Neural Network on combined data
- Result: Model robust against both normal and adversarial inputs

---

## 📊 Results

| Metric | Value |
|--------|-------|
| Neural Network Accuracy | 98.62% |
| Random Forest Accuracy | ~98% |
| XGBoost Accuracy | ~98% |
| Final Ensemble Accuracy | **Best of all** |

---

## 🔮 Future Goals (Autonomous IDS)

- [ ] 24/7 autonomous operation loop
- [ ] Auto-generate new attack variants and retrain
- [ ] Continuous self-improvement pipeline
- [ ] Alert system (email/Telegram notifications)
- [ ] Web dashboard for live monitoring
- [ ] Docker deployment for production

---

## 👥 Team

| Name | Role |
|------|------|
| [Your Name] | ML Engineer, Developer |
| [Team Member 2] | Data Preprocessing, Research |
| [Team Member 3] | Real-Time Module, Testing |

---

## 📄 Dataset Reference

**NSL-KDD Dataset**  
University of New Brunswick  
https://www.unb.ca/cic/datasets/nsl.html

---

## 📝 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
