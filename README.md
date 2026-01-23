# 🛟 AI Lifeguard  
### Intelligent Drowning Detection System (Edge AI)

AI Lifeguard is an **edge-based intelligent drowning detection system**
designed to enhance water safety by detecting high-risk drowning behaviors
in real time using computer vision and deep learning.

This project focuses on **real-time underwater video analysis**
deployed on **NVIDIA Jetson Orin Nano**, enabling low-latency alerts
without relying on cloud connectivity.

> ⚠️ This project is a **research & prototype system**  
> intended for academic and preventive safety applications,  
> not for certified medical or rescue deployment.

---

## 🎯 Project Objectives
- Detect **potential drowning behaviors** from underwater video streams
- Perform **real-time inference on edge devices**
- Reduce response time using **on-site alerts**
- Demonstrate an **end-to-end AI + hardware system design**

---

## 🧠 Key Features
- 🎥 Underwater camera-based video capture
- 🧍 Human pose estimation using MediaPipe
- 🤖 Deep learning classification (EfficientNet-based)
- ⚡ Edge inference on Jetson Orin Nano
- 🔊 Real-time audio alerts via speaker
- 📊 Visual monitoring through dashboard / monitor
- 💾 Event logging via local SSD

---

## 🏗️ System Architecture

The system is designed using an **edge-centric architecture**
to minimize latency and ensure reliable operation in environments
with limited or no internet connectivity.

Camera → Jetson Orin Nano → AI Inference
↓
Speaker / Monitor / Dashboard
↓
Emergency Equipment (Prototype)


**Core Components**
- **Camera**: Captures real-time underwater video
- **Jetson Orin Nano**: Runs pose estimation and AI models
- **Speaker**: Emits warning alerts when drowning is detected
- **Monitor / Dashboard**: Displays live feed and system status
- **SSD**: Stores logs and inference metadata
- **Emergency Equipment (Prototype)**: Triggered upon detection

---

## 🤖 AI Pipeline
1. Video stream acquisition
2. Human pose extraction (MediaPipe)
3. Feature preprocessing
4. CNN-based classification (EfficientNet)
5. Drowning risk decision logic
6. Alert & visualization output

---

## 📂 Project Structure

AI-Lifeguard/
├── src/
│ ├── Video_mediapipe.py # Pose estimation & video processing
│ └── Camere-GUI.py # Camera interface & visualization
├── experiments/
│ └── Model 1 EffecienceNet.ipynb
├── docs/
│ └── system_architecture.png
├── README.md
└── .gitignore


---

## 🚫 Dataset & Model Weights
- Training datasets are **not included**
  due to privacy and ethical considerations
- Pretrained model weights (`.pt`) are excluded
  to keep the repository lightweight and reproducible

This repository focuses on:
- System design
- AI pipeline logic
- Deployment strategy

---

## 🛠️ Technology Stack
- Python
- OpenCV
- MediaPipe
- PyTorch
- EfficientNet
- NVIDIA Jetson Orin Nano
- Edge AI deployment

---

## 🧪 Use Case Scenarios
- Swimming pools
- Training pools
- Controlled aquatic environments
- Research & safety monitoring systems

---

## 🧠 Key Engineering Insights
- Edge AI significantly reduces detection latency
- Pose-based features are robust under varying lighting
- Real-time constraints require efficient model design
- Hardware–software co-design is critical for reliability

---

## ⚠️ Disclaimer
This system is a **prototype for research and preventive safety purposes**  
and must not be used as a replacement for certified lifeguards
or professional rescue systems.

---

## 👤 Author
Developed by **tathana**  
Computer Engineering & Artificial Intelligence  
Capstone / Research Project
