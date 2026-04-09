# FastAPI Learning Project

This project is created **for learning FastAPI**.

---

## 🚀 Steps to Set Up the Project

### **Step 1: Create the Python Virtual Environment (venv)**

Make sure you are inside your project directory (e.g., `<BASE_PATH>/myproject/`):

```bash
python -m venv venv
```

---

### **Step 2: Activate the Virtual Environment**

**Windows:**

```bash
.\venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

---

### **Step 3: Install Dependencies from `requirements.txt`**

```bash
pip install -r requirements.txt
```

---

### **Step 4: Initialize the Database**

```bash
python init_db.py
```

---

### **Step 5: Run the FastAPI Server**

```bash
uvicorn main:app --host localhost --port 8000 --reload
```

---

## 📌 Additional Notes

* The **`app/version-basic`** branch contains the most basic version of the app.
* Additional branches will be added as the application is developed to more advanced levels — keep an eye on them.
* There will be **no `main` branch** for this repository.