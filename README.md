# COPD Prediction System - Setup Instructions

## Prerequisites
1.  **Python 3.10+**
2.  **Microsoft SQL Server** (Running and accessible)
3.  **ODBC Driver 17 for SQL Server**

## Setup Steps

1.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configure Database**
    - Open `copd_project/settings.py`.
    - Locate the `DATABASES` section.
    - Update `NAME`, `USER`, and `PASSWORD` with your SQL Server credentials.
    - Ensure your SQL Server has a database named `COPD_DB` (or whatever you named it).

3.  **Run Migrations**
    ```bash
    python manage.py makemigrations accounts prediction
    python manage.py migrate
    ```

4.  **Create Admin User**
    ```bash
    python manage.py createsuperuser
    ```

5.  **Run the Server**
    ```bash
    python manage.py runserver
    ```

6.  **Access the Application**
    - Open your browser to `http://127.0.0.1:8000`.

## Notes
- **Machine Learning**: The current model uses a mock prediction for demonstration. To use a real DBN, ensure you have the necessary libraries (`tensorflow`, etc.) and a trained model file.
- **Chatbot**: The chatbot is rule-based. You can expand it in `chatbot/views.py`.
