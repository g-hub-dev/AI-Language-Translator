# LangTranslate AI Studio 🌐✨

A high-performance, minimalist full-stack translation workspace powered by **FastAPI** and the **Gemini 2.5 Flash** model. This platform delivers context-aware linguistic translations across 20+ global languages, featuring zero-latency UI swapping, structural character layout counters, and robust regional language support for Indian dialects.

---

## 🚀 Architectural Features

- **Gemini 2.5 Flash Integration**: Powered by Google AI Studio's low-latency inference engine for real-time semantic token handling.
- **Regional Indian Language Support**: Seamless high-fidelity translations across major languages including **Hindi, Telugu, Tamil, Bengali, and Marathi**.
- **Context-Aware Language Swapping**: A one-click interactive fluid toggle (`⇄`) that instantly flips the source and target languages while dynamically transferring active text payloads.
- **Persistent Translation History**: Uses native browser `localStorage` APIs to cache past translations safely on the user's machine—rendering persistent records even across session refreshes.
- **Premium Workspace UI**: Built with a sleek, minimalist light-themed palette utilizing soft neutral drop-shadow boundaries and professional focus transitions.

---

## 🛠️ System Tech Stack

- **Backend**: Python 3.10+, FastAPI, Uvicorn, Google Generative AI SDK, Python-Dotenv
- **Frontend**: Semantic HTML5, CSS3 Custom Properties (Variables), Vanilla JavaScript (ES6+ Web APIs)

---

## 📁 Repository Structure

```text
ai_translator_project/
├── backend/
│   ├── main.py          # Core FastAPI Server & Gemini API orchestration
│   ├── .env             # Private Developer API Key Configuration (Local Only)
│   └── venv/            # Python Isolated Virtual Environment
├── frontend/
│   └── index.html       # Single-Page App Layout, Premium CSS Workstyles, & Fetch APIs
└── .gitignore           # Global directory boundaries preventing API exposure