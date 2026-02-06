# Numerology Chatbot

A hybrid ML-powered numerology chatbot that provides life-path calculations, compatibility checks, and conversational numerology insights.

## Quickstart (Windows)

1. Create and activate a virtual environment:

```powershell
python -m venv numerology_env
.\numerology_env\Scripts\activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the backend server:

```powershell
python backend/app.py
```

4. Open the frontend:

- Open `frontend/index.html` in your browser (or serve it with a static server).

## Project layout

- `backend/` — Flask API and numerology engine
- `frontend/` — minimal web UI
- `models/` — training scripts and data

## Notes

- The backend exposes endpoints under `/api/v1/*` (see `backend/app.py`).
- If you want to train models, run `python models/train_model.py`.
- For production, configure a proper WSGI server and secure secrets.
