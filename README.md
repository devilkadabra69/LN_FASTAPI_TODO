## This project is only for learning the fastapi 

### Steps to setup this project

#### Step1: create python environment (venv)
- make sure you are in the working directory (ex:- <BASE_PATH>/myproject/)
```python
    python -m venv venv
```
### Step2: activate python environment (venv)
```shell
    .\venv\Scripts\activate
```

### Step3: install the dependency from requirements.txt
```python
    pip -r install requirements.txt
```

### Step4: create a db file with help of init_db.py
```python
    python init_db.py
```

### Step5: spin the fastapi server
```shell
    uvicorn main:app --host localhost --port 8000 --reload
```

### I will be adding more branches to this project 
## - NOTE: app/version-basic branch will be just basic app
## - NOTE: Other branches i'm planning to develope this app to advance level so do check other branches to as i post
## - NOTE: I will not merge anything in main branch as this is just practice application