

# ✈️ Flight Price Prediction using Machine Learning

## 📌 Project Overview

This project presents an end-to-end Machine Learning solution for predicting flight ticket prices using historical flight data. The solution includes the development of a regression model, deployment through a Flask REST API, Docker containerization, and scalable deployment on **Google Kubernetes Engine (GKE)** within **Google Cloud Platform (GCP)**.

---

## 🎯 Project Objectives

- Develop a regression model to accurately predict flight prices.
- Expose the trained model through a Flask REST API for real-time predictions.
- Package the application using Docker for portability.
- Deploy the application on Google Kubernetes Engine (GKE) for scalability and high availability.

---

## 🏗️ Project Architecture

```text
                 flights.csv
                      │
                      ▼
             Data Preprocessing
                      │
                      ▼
            Feature Engineering
                      │
                      ▼
        Regression Model (XGBoost)
                      │
                      ▼
       model.pkl & encoder.pkl
                      │
                      ▼
              Flask REST API
                      │
                      ▼
             Docker Container
                      │
                      ▼
             Docker Hub Registry
                      │
                      ▼
      Google Kubernetes Engine (GKE)
                      │
                      ▼
          Kubernetes LoadBalancer
                      │
                      ▼
         Flight Price Prediction API
```

---

## 📂 Dataset

**Dataset:** `flights.csv`

### Dataset Features

| Feature | Description |
|----------|-------------|
| travelCode | Travel Identifier |
| userCode | User Identifier |
| from | Departure City |
| to | Destination City |
| flightType | Flight Class |
| agency | Booking Agency |
| distance | Flight Distance |
| time | Flight Duration |
| date | Journey Date |
| price | Flight Ticket Price (Target Variable) |

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Flask
- HTML5 / CSS3
- Joblib
- Docker
- Kubernetes
- Google Cloud Platform (GCP)
- Google Kubernetes Engine (GKE)

---

# 1️⃣ Regression Model Development

A regression model was developed using the **flights.csv** dataset to predict airline ticket prices.

### Workflow

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Feature Selection
- Categorical Encoding
- Model Training
- Hyperparameter Tuning
- Model Evaluation

### Algorithms Evaluated

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor

### Final Model

**XGBoost Regressor**

### Evaluation Metrics

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

### Model Artifacts

```text
flight_price_model.pkl
encoders.pkl
```

---

# 2️⃣ REST API Development

A Flask REST API was developed to provide real-time flight price predictions.

## API Endpoint

```http
POST /predict
```

### Sample Request

```json
{
"from": "Recife (PE)",
 "to": "Florianopolis (SC)",
 "flightType": "firstClass",
 "time": 2,
 "distance": 550,
 "agency": "FlyingDrops",
 "date_of_journey": "9/26/2026"
}
```

### Sample Response

```json
{
    "prediction": 1496.3558349609375
}
```

### Features

- Accepts JSON requests
- Performs data preprocessing
- Loads trained model
- Returns predicted flight price
- Supports real-time inference

### Deploy the web app and prediction api using Flask 

Create a new environment
```
python -m venv .venv
```
Activate the environment
```
.venv\Scripts\activate
```
Run the requirements file
```
pip install -r requirements.txt
```

Run python file 
```
python app.py
```

open http://127.0.0.1:8080 in browser to predict the filght price prediction

Enter the values, and click on 'Predict Price' to see the results


---

# 3️⃣ Docker Containerization

The Flask application and trained model were packaged into a Docker container to ensure consistency across development, testing, and production environments.

### Build Docker Image

```bash
docker build -t flight-price-prediction .
```

### Run Docker Container

```bash
docker run -p 8080:8080 flight-price-prediction
```

---

# 4️⃣ Kubernetes Deployment on Google Cloud Platform (GCP)

The Dockerized application was deployed on **Google Kubernetes Engine (GKE)** to achieve scalability, reliability, and efficient resource utilization.

## Deployment Workflow

1. Train the regression model.
2. Save the trained model (`flight_price_model.pkl`) and encoder (`encoders.pkl`).
3. Develop the Flask REST API.
4. Build the Docker image.
5. Push the Docker image to Docker Hub.
6. Create a Google Kubernetes Engine (GKE) cluster.
7. Connect to the cluster using `kubectl`.
8. Deploy the application using a Kubernetes Deployment.
9. Expose the application using a Kubernetes LoadBalancer Service.
10. Access the application through the external IP assigned by GKE.

### Kubernetes Resources

- Deployment
- ReplicaSet
- Pods
- LoadBalancer Service

### Deployment Commands

#### Method 1:

```bash

 git clone https://github.com/lathareddyh/FlightPricePrediction.git
 
 cd FlightPricePrediction/
 
 export PROJECT_ID=flightapi-501805
 
 docker build -t gcr.io/${PROJECT_ID}/flightapi-app:v1 .
 
 docker images
 
 gcloud auth configure-docker gcr.io
 
 docker push gcr.io/${PROJECT_ID}/flightapi-app:v1
 
 gcloud config set compute/zone us-central1
 
 gcloud container clusters create flightapi-cluster --num-nodes=1
 
 kubectl create deployment flightapi-deploy --image=gcr.io/${PROJECT_ID}/flightapi-app:v1
 
 kubectl get pods
 
 gcloud services enable cloudresourcemanager.googleapis.com
 
 gcloud artifacts repositories add-iam-policy-binding gcr.io     --location=us     --member="serviceAccount:592199506098-compute@developer.gserviceaccount.com"     --role="roles/artifactregistry.reader"
  
 kubectl rollout restart deployment flightapi-deploy -n default

 kubectl expose deployment flightapi-deploy --type=LoadBalancer --port 80 --target-port 8080

 kubectl get service

 gcloud container clusters get-credentials flightapi-cluster --region us-central1 --project flightapi-501805 
```

#### Method 2: 

```bash
kubectl apply -f deployment.yaml
```

```bash
kubectl apply -f service.yaml
```

Verify deployment:

```bash
kubectl get deployments
```

```bash
kubectl get pods
```

```bash
kubectl get services
```

Scale the deployment:

```bash
kubectl scale deployment flightapi-deploy --replicas=3
```

---

## 📁 Project Structure

```text
FlightPricePrediction/
│
├── app.py
├── config.py
├── requirements.txt
├── Dockerfile
├── deployment.yaml
├── service.yaml
├── models/
│   ├── model.pkl
│   └── encoders.pkl
├── data/
│   └── flights.csv
├── notebooks/
│   └── Voyage.ipynb
├── templates/
│   ├── index.html
│   └── result.html
├── static/
│   └── style.css/
└── README.md
```

---

## 📚 Learning Outcomes

This project demonstrates practical experience in:

- Machine Learning Regression
- Feature Engineering
- Model Evaluation
- Flask REST API Development
- Docker Containerization
- Kubernetes Orchestration
- Google Kubernetes Engine (GKE)
- Google Cloud Platform (GCP)
- Production-ready Machine Learning Deployment

---

## 👩‍💻 Author

**Latha Palle**  
Junior Data Scientist

---

## 📄 License

This project is created for educational and demonstration purposes.