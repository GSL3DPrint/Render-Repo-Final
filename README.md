# 3D Print Quote Backend (Render-friendly)

This is a lightweight backend for calculating 3D print volume and weight from STL files.

## Running locally
```bash
pip install -r requirements.txt
python app.py
```

## Deploying to Render
1. Push this folder to a new GitHub repository.
2. In Render, click "New Web Service".
3. Connect your GitHub repo.
4. Use `pip install -r requirements.txt` as Build Command.
5. Use `gunicorn app:app` as Start Command.
6. Set `PYTHON_VERSION` to `3.10.12` in environment variables.
