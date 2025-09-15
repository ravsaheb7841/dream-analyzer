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

DreamAnalyzer
```
├── dream_analyzer/
│   ├── __init__.py
│   ├── app.py/
│   ├── routes.py
│   ├── static/
│   │   └── images/
│   ├── templates/
│   │   └── index.html
│   └── utils/
│       ├── ai_models.py
│       └── prompt_generator.py
├── tests/
│   └── test_app.py
├── .env
├── requirements.txt
├── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/ravsaheb7841/dream-analyzer.git
cd dream-analyzer
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the project root and add your API keys:
```
OPENAI_API_KEY=your_openai_key
STABILITY_API_KEY=your_stability_key
HUGGINGFACE_API_KEY=your_huggingface_key
```

### 4. Run the Application
```bash
python -m dream_analyzer.app
```