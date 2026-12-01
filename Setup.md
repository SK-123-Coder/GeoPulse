# Python Project Setup & Run

## 1. Clone or Open Project
```bash
cd my_project
```

## 2. Create Virtual Environment
```bash
python -m venv venv
```

## 3. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

## 4. Install Dependencies
```bash
pip install -r requirements.txt
```

## 5. Run Python Project
```bash
python main.py
```

## 6. Deactivate Virtual Environment
```bash
deactivate
```

## Notes
- Add `venv/` to `.gitignore`.
- Store project dependencies in `requirements.txt`.
- To generate requirements:
```bash
pip freeze > requirements.txt
```