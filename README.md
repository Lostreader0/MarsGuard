<div align="center">

# 🪐 MarsGuard
### Martian Terrain Intelligence using Deep Learning

<img src="assets/mars_rover.png" width="100%" alt="MarsGuard Banner">

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.21-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-3.15-D00000?style=for-the-badge&logo=keras)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Accuracy](https://img.shields.io/badge/Accuracy-84.5%25-success?style=for-the-badge)

**Explore Mars. Decode Its Terrain.**

[🚀 Live Demo](https://marsguard.streamlit.app/) • [📂 NASA Dataset](https://zenodo.org/records/15995036)

</div>

---

## 🌌 About

MarsGuard is a CNN-powered terrain classification system trained on real Martian imagery captured by NASA's Curiosity rover.

The project transforms semantic segmentation annotations from the **NASA AI4MARS dataset** into a balanced image classification dataset, exploring the potential of deep learning for planetary terrain awareness.

## 🪨 Terrain Categories

<div align="center">

| Soil | Bedrock | Sand | Big Rock |
|:---:|:---:|:---:|:---:|
| <img src="sample_images/soil_1.jpg" width="150"> | <img src="sample_images/bedrock_1.jpg" width="150"> | <img src="sample_images/sand_1.jpg" width="150"> | <img src="sample_images/big_rock_1.jpg" width="150"> |
| Loose surface | Solid rock | Granular deposits | Large obstacles |

</div>

## 📊 Performance

<div align="center">

| Test Accuracy | Macro F1 | Dataset | Classes |
|:---:|:---:|:---:|:---:|
| **84.5%** | **0.85** | **4,000** | **4** |

</div>

| Metric | Baseline CNN | Optimized CNN |
|---|---:|---:|
| Accuracy | 80.0% | **84.5%** |
| Test Loss | 0.5652 | **0.4755** |
| Macro F1 | 0.81 | **0.85** |
| Correct Predictions | 480/600 | **507/600** |

The optimized model achieved a **22.5% reduction in classification errors**.

## 🧠 CNN Architecture

```mermaid
flowchart LR
    A["Input<br/>128×128×3"] --> B["Conv Block<br/>32 Filters"]
    B --> C["Conv Block<br/>64 Filters"]
    C --> D["Conv Block<br/>128 Filters"]
    D --> E["Conv Block<br/>256 Filters"]
    E --> F["Global Average<br/>Pooling"]
    F --> G["Dense 128<br/>Dropout 0.4"]
    G --> H["Softmax<br/>4 Classes"]

    style A fill:#370617,color:#fff
    style B fill:#6A040F,color:#fff
    style C fill:#9D0208,color:#fff
    style D fill:#DC2F02,color:#fff
    style E fill:#E85D04,color:#fff
    style F fill:#F48C06,color:#000
    style G fill:#FAA307,color:#000
    style H fill:#FFBA08,color:#000
```

- Batch normalization and max pooling
- Image augmentation and dropout
- Adam optimizer with adaptive learning rate
- Early stopping and model checkpointing

## 🛰️ Dataset Engineering

| Property | Details |
|---|---|
| Source | NASA AI4MARS — Merged 0.6 |
| Rover | Curiosity |
| Matched Image-Mask Pairs | 16,064 |
| Patch Resolution | 128 × 128 |
| Terrain Purity Threshold | ≥90% |
| Training Samples | 2,800 |
| Validation Samples | 600 |
| Testing Samples | 600 |

**Engineering challenges addressed:**

- Severe terrain class imbalance
- Unlabeled segmentation regions
- Overfitting and similar terrain textures
- Same-source image leakage across dataset splits

## 📈 Model Evaluation

<div align="center">

### Confusion Matrix

<img src="confusion_matrix.png" width="65%">

### Sample Predictions

<img src="predictions.png" width="95%">

</div>

## 🚀 Application Features

- Real-time terrain classification
- Upload custom images or explore NASA samples
- Interactive class probability visualization
- CNN architecture visualization
- Model performance comparison
- Dataset distribution analysis
- Custom Martian-themed interface

## ⚙️ Run Locally

Requires Python 3.11 recommended.

```bash
git clone https://github.com/Lostreader0/MarsGuard.git
cd MarsGuard

python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## 📁 Repository Structure

```text
MarsGuard/
├── assets/
├── sample_images/
├── .streamlit/
├── app.py
├── marsguard.keras
├── class_names.json
├── metrics.json
├── training_environment.json
├── confusion_matrix.png
├── predictions.png
├── requirements.txt
└── README.md
```

## 🔭 Future Scope

- Full-image semantic segmentation
- Explainable AI using Grad-CAM
- Terrain traversability estimation
- Edge AI deployment for robotic systems

## 📚 Acknowledgements

- [NASA AI4MARS Dataset](https://data.nasa.gov/dataset/ai4mars-a-dataset-for-terrain-aware-autonomous-driving-on-mars)
- [AI4MARS — Zenodo](https://zenodo.org/records/15995036)
- TensorFlow, Keras and Streamlit

MarsGuard is an independent academic research prototype trained on selected terrain patches, not a mission-certified navigation system. Model confidence scores are not calibrated uncertainty estimates. The banner is an AI-generated artistic visualization.

---

<div align="center">

### 👩‍💻 Developed by Dhriti Gupta

B.Tech Computer Science and Engineering | SRM IST

[![GitHub](https://img.shields.io/badge/GitHub-Lostreader0-181717?style=for-the-badge&logo=github)](https://github.com/Lostreader0)

**Bridging Deep Learning and Planetary Exploration.**

⭐ Star this repository if you find it interesting!

</div>