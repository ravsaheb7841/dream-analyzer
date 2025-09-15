# 🌙 Dream Analyzer

Dream Analyzer is an AI-powered web app that generates **visual dream representations** and analyzes dream descriptions using multiple AI models.

---

## 🚀 Features
- 🖼️ Generate dream-inspired images using:
  - OpenAI (DALL·E)
  - Stability AI (Stable Diffusion)
  - Hugging Face (SDXL)
- ✨ Automatic fallback to placeholder images if APIs fail
- 🔎 Enhanced prompt generation with visual keyword extraction
- 🌍 Web-based interface built with Flask
- 🛡️ Secure API key handling with `.env`

---

## 📂 Project Structure

DreamAnalyzer/
│── app/
│ ├── static/generated_images/ # Generated images saved here
│ ├── models/
│ │ └── image_generator.py # Dream image generation logic
│ ├── routes.py # Flask routes
│ └── init.py # Flask app initialization
│── run.py # Application entry point
│── requirements.txt # Python dependencies
│── .env.example # Example environment variables
│── README.md # Project documentation



---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/ravsaheb7841/dream-analyzer.git
cd dream-analyzer
