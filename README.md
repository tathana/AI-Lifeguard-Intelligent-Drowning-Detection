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

## 📦 Scope of This Repository

AI Lifeguard grew out of two parallel, collaborating teams at Walailak University
(Computer Engineering & AI), advised by Dr. Asanchai Sukkue: a **research team** that
authored the engineering thesis and led the YOLO-based model development, and the
**innovation/competition team** (which I was part of) that worked on productization,
data collection, and the business case for innovation awards (TIA/NIA). The two teams
shared data and model results throughout.

This repository holds the **early-stage prototype** I personally built — pose-estimation +
GUI on a desktop, using MediaPipe and an EfficientNet classifier (`src/`, `experiments/`).

The system that was actually taken to competition — YOLO-based detection deployed on an
NVIDIA Jetson Orin Nano, with full hardware integration — was developed by the research
team and lives on that hardware, not in this repo. My own direct contributions on that side
were **data collection and supporting the YOLO model evaluation**, alongside the
GUI/pose-estimation prototyping shown here.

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
│ └── Architecture.png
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

## 📊 Team Results — Final YOLO-Based System

The production detection model (built by the team, part of the capstone thesis
"Development of a Drowning Detection Using Artificial Intelligence and Image Processing
Technology", Walailak University, 2025) compared five YOLO versions on a held-out
validation set (Swimming vs. Drowning classes):

| Model | Precision | Recall | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|---|---|
| YOLOv5su | 0.847 | 0.965 | 0.960 | 0.653 |
| YOLOv8s | 0.874 | 0.963 | 0.942 | 0.664 |
| **YOLOv9s** 🏆 | **0.904** | **0.994** | 0.959 | **0.726** |
| YOLO11s | 0.919 | 0.872 | 0.908 | 0.649 |
| YOLO12s | 0.850 | 0.778 | 0.911 | 0.698 |

**YOLOv9s** was selected as the production model — best balance of precision/recall and the
smallest parameter count (7.2M) among the top performers.

**Recognition & IP from this project**: Thailand Research Expo 2025 (Silver Medal), NIA
Thailand Innovation Awards 2025 (Top 10 National Finalist), published at FAIML 2025 (ACM),
and two filed patent applications (drowning detection device, automatic life-ring launcher).

---

## ⚠️ Disclaimer
This system is a **prototype for research and preventive safety purposes**  
and must not be used as a replacement for certified lifeguards
or professional rescue systems.

---

## 👤 Team & My Role
AI Lifeguard was built by two parallel teams at Walailak University's Computer Engineering
& AI program, advised by Dr. Asanchai Sukkue — a research team (engineering thesis, YOLO
model development) and an innovation/competition team, which I was part of.

**My contributions**: built the early GUI + MediaPipe pose-estimation prototype shown in
this repository, participated in dataset collection, and supported evaluation of the YOLO
model candidates for the final system.
