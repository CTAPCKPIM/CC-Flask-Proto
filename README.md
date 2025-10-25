# CC-Flask-Proto (Cloud Computing Flask Prototype) ☁️

A minimalist Python Flask web service designed to demonstrate Platform as a Service (PaaS) deployment capabilities. The application provides essential utilities and is deployed on Render.com.

## 🚀 Features

The application displays three simple utilities on its root page:

* **Current Date** 📅: Displays the current date.
* **Current Time** ⏱️: Shows the current time in the UTC standard.
* **Randomizer** 🎲: Generates a random number between 1 and 6.

## ⚙️ Technologies

* Python
* Flask (Web Framework)
* Gunicorn (Production WSGI Server)
* Render.com (PaaS Provider)

## 💻 Local Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/CTAPCKPIM/CC-Flask-Proto.git
    ```
2.  **Setup virtual environment:**
    ```bash
    python -m venv venv
    # Activate: . venv/Scripts/activate (Linux/macOS/Bash) or venv\Scripts\activate (Windows)
    # Deactivate: deactivate
    ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run the application:**
    ```bash
    python app.py
    ```
    (Access the app at `http://127.0.0.1:5000/`)
