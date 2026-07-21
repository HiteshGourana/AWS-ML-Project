# 🎓 Student Marks Predictor

An end-to-end **MLOps project** that predicts a student's **Physics marks** from their **Maths** and **English** scores, powered by **AWS SageMaker** and served via a **FastAPI** backend.

---

## 🏗️ Architecture

```
[HTML Frontend] → [FastAPI Backend] → [AWS API Gateway] → [AWS SageMaker Model]
```

---

## 📁 Project Structure

```
sagemaker/
├── api/
│   ├── __init__.py         # Python package marker
│   └── app.py              # FastAPI application & prediction endpoint
├── config/
│   └── settings.py         # Centralized configuration (API URLs, server settings)
├── frontend/
│   └── index.html          # HTML UI for entering student scores
├── ml/
│   └── train_model.py      # Model training pipeline script
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 🚀 Getting Started

### 1. Create and activate a virtual environment
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the FastAPI backend
```bash
uvicorn api.app:app --host 0.0.0.0 --port 5000 --reload
```

### 4. Open the frontend
Open `frontend/index.html` in your browser.

---

## ⚙️ Configuration

All configuration lives in [`config/settings.py`](config/settings.py):

| Key | Description |
|---|---|
| `API_GATEWAY_URL` | AWS API Gateway endpoint for SageMaker inference |
| `HOST` | Server bind host |
| `PORT` | Server bind port |

---

## 🔗 API Reference

### `POST /predict`

**Request Body:**
```json
{
  "maths": 70.0,
  "english": 60.0
}
```

**Response:**
```json
{
  "status": "success",
  "prediction": { "prediction": 75.4 }
}
```

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend API | FastAPI, Uvicorn |
| ML Inference | AWS SageMaker |
| API Gateway | AWS API Gateway |
| ML Libraries | scikit-learn, pandas, joblib |
