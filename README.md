# Heart Disease Prediction API with FastAPI, Docker, and Render

## Project Overview

This project implements a simple machine learning API to predict the presence of heart disease based on various patient parameters. The API is built using **FastAPI**, containerized with **Docker**, and designed for deployment on cloud platforms like **Render**.

The primary objective of this assignment was to demonstrate proficiency in:
- Building a RESTful API with FastAPI.
- Training a basic machine learning classifier.
- Dockerizing a Python application.
- Deploying a Dockerized application to a cloud hosting service (Render).

## Features

- **Health Check (`GET /health`):** Checks if the API is running and the ML model is loaded.
- **Model Info (`GET /info`):** Provides details about the loaded ML model and expected features.
- **Prediction (`POST /predict`):** Accepts patient data and returns a binary prediction (true/false) for heart disease.
- **Dockerized:** Ensures consistent environment across development and deployment.
- **Swagger UI:** Automatic interactive API documentation available at `/docs`.

## Technologies Used

- **Python 3.10+**
- **FastAPI:** High-performance web framework for building APIs.
- **Pydantic:** For data validation and settings management.
- **Uvicorn:** ASGI server for running FastAPI.
- **scikit-learn:** For machine learning model training (e.g., Logistic Regression).
- **Pandas:** For data manipulation.
- **Joblib:** For saving and loading the trained ML model.
- **Docker:** For containerization.
- **Render:** Cloud platform for deployment.

---

## Setup Instructions

Follow these steps to set up and run the project locally.

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPO_URL_HERE>
cd heart-disease-prediction-api
(Replace <YOUR_GITHUB_REPO_URL_HERE> with your actual GitHub repository URL)

2. Create and Activate Virtual Environment
Bash

python -m venv venv
.\venv\Scripts\activate   # On Windows PowerShell
# source venv/bin/activate # On Linux/macOS
3. Install Dependencies
Bash

pip install -r requirements.txt
(If requirements.txt is not yet created or complete, install manually: pip install "fastapi[standard]" scikit-learn pandas joblib and then run pip freeze > requirements.txt)

4. Train the Machine Learning Model
Run the training script to generate the heart_model.joblib file:

Bash

python train_model.py
(This will create the model/heart_model.joblib file.)

5. Run the FastAPI Application Locally (without Docker)
You can test the FastAPI app directly:

Bash

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
Then, access the API documentation at http://localhost:8000/docs.

Dockerization
To run the application using Docker, ensure Docker Desktop is installed and running on your system.

1. Build and Run Docker Containers
First, deactivate your virtual environment:

Bash

deactivate
Then, build and run the Docker containers using docker compose:

Bash

docker compose up --build
This will build the Docker image (if not already built) and start the container.

2. Access the Dockerized API
Once the container is running, access the API documentation at: http://localhost:8000/docs

Deployment to Render
This project is configured for deployment on Render using Docker.

Push to GitHub: Ensure your entire project (excluding venv/ and __pycache__/ etc., via .gitignore) is pushed to a GitHub repository.

Create a New Web Service on Render:

Go to your Render Dashboard.

Click "New Web Service".

Connect your GitHub repository.

Select "Docker" as the Runtime.

Specify a unique "Web Service Name" (e.g., my-heart-disease-predictor).

Leave "Build Command" and "Start Command" empty, as Render will use your Dockerfile and CMD instruction.

Click "Create Web Service".

Render will automatically detect your Dockerfile, build the image, and deploy your application. You will get a live URL once deployment is complete.

API Endpoints
GET /health:

Description: Checks if the API and model are operational.

Response: {"status": "OK", "model_loaded": true}

GET /info:

Description: Provides information about the ML model.

Response: {"model_type": "Trained Classifier", "feature_list": ["age", "sex", ...]}

POST /predict:

Description: Predicts the presence of heart disease based on input features.

Request Body (JSON Example):

JSON

{
  "age": 63,
  "sex": 1,
  "cp": 3,
  "trestbps": 145,
  "chol": 233,
  "fbs": 1,
  "restecg": 0,
  "thalach": 150,
  "exang": 0,
  "oldpeak": 2.3,
  "slope": 0,
  "ca": 0,
  "thal": 1
}
Response (JSON): {"heart_disease": true/false}

Live_Deployment_URL : https://heart-disease-prediction-298v.onrender.com