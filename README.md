AI-Powered Pothole Detection and Reporting System

Overview

The AI-Powered Pothole Detection and Reporting System is a smart web-based platform designed to detect potholes and damaged road surfaces using computer vision and machine learning. The system captures images from a mobile or desktop camera, analyzes them using a YOLO-based object detection model, and automatically records the location using GPS coordinates.

The detected reports are displayed on an interactive Google Maps dashboard, allowing road maintenance authorities and municipal bodies to visualize hazardous locations, monitor reports, and prioritize repairs.

---

Problem Statement

Potholes are one of the major causes of road accidents, vehicle damage, traffic congestion, and public inconvenience. Traditional reporting methods are often slow, manual, and inefficient.

This project aims to:

- Automate pothole detection.
- Collect precise GPS coordinates.
- Generate digital reports instantly.
- Visualize pothole locations on a map.
- Assist municipalities in infrastructure maintenance.

---

Objectives

- Detect potholes using Artificial Intelligence.
- Capture real-time images from device cameras.
- Retrieve user GPS coordinates automatically.
- Store reports in a centralized database.
- Display reports on an interactive map.
- Support future integration with Android applications.
- Improve road safety and maintenance efficiency.

---

Features

AI Detection

- YOLO Object Detection Model
- Real-Time Image Analysis
- Confidence Score Calculation
- Automatic Classification

Location Tracking

- GPS Coordinate Collection
- Accurate Latitude and Longitude Recording
- Automatic Location Tagging

Interactive Dashboard

- Google Maps Integration
- Marker Visualization
- Heatmap Support
- Marker Clustering
- Location Filtering

Reporting

- Report Storage
- Confidence Display
- Detection Status Display
- Timestamp Recording
- Report History

User Interface

- Camera Preview
- Capture and Analyze Button
- Manual Marker Placement
- Search and Filter Options
- Responsive Design

---

Technology Stack

Frontend

- HTML5
- CSS3
- JavaScript
- Google Maps JavaScript API

Backend

- Django
- Django REST Framework

AI / Machine Learning

- YOLO (You Only Look Once)
- Ultralytics

Database

- SQLite (Development)
- PostgreSQL (Production Ready)

Other Libraries

- Pillow
- NumPy
- OpenCV
- Gunicorn
- WhiteNoise

---

System Architecture

User Device
↓
Camera Capture
↓
Frontend Dashboard
↓
Django REST API
↓
YOLO Detection Model
↓
Detection Result
↓
Database Storage
↓
Google Maps Dashboard
↓
Visualization and Reporting

---

Project Workflow

Step 1: Capture Image

The user captures an image using the built-in camera.

Step 2: Retrieve GPS Coordinates

The browser retrieves the device location using the Geolocation API.

Step 3: Upload Data

The image and GPS coordinates are sent to the Django backend.

Step 4: AI Analysis

The YOLO model analyzes the image and determines whether a pothole exists.

Step 5: Generate Report

The backend stores:

- Image
- Latitude
- Longitude
- Status
- Confidence Score
- Timestamp

Step 6: Display on Map

The report is visualized as a marker on Google Maps.

---

Database Schema

Report Table

Field| Type
id| Integer
image| ImageField
uploaded_at| DateTime
latitude| Float
longitude| Float
status| CharField
confidence| Float
notes| TextField

Status Values

- intact
- pothole_detected
- unknown

---

API Endpoints

Upload Report

POST

/api/upload/

Parameters

- image_base64
- latitude
- longitude

Response

{
  "report": {
    "id": 1,
    "latitude": 12.8221,
    "longitude": 77.6471,
    "status": "pothole_detected",
    "confidence": 0.91
  }
}

Nearby Reports

GET

/api/nearby/

Returns nearby reports.

All Reports

GET

/api/all/

Returns all stored reports.

---

Installation

Clone Repository

git clone https://github.com/yourusername/pothole-detection-system.git

cd pothole-detection-system

Create Virtual Environment

python -m venv venv

Windows

venv\Scripts\activate

Linux

source venv/bin/activate

Install Requirements

pip install -r requirements.txt

Database Migration

python manage.py makemigrations

python manage.py migrate

Create Superuser

python manage.py createsuperuser

Run Server

python manage.py runserver

---

Project Structure

project/
│
├── manage.py
│
├── pothole_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── reports/
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── api_views.py
│   ├── urls.py
│   └── detection.py
│
├── models/
│   └── pothole_model.pt
│
├── media/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── templates/
    └── dashboard.html

---

Future Enhancements

- Android Application
- Live Video Detection
- Multi-Class Road Damage Detection
- Crack Detection
- Road Quality Assessment
- Offline Mode
- Notification System
- Admin Analytics Dashboard
- Severity Scoring
- Government API Integration

---

Advantages

- Automated Reporting
- Faster Road Damage Detection
- Reduced Manual Inspection
- Accurate GPS Tracking
- Real-Time Monitoring
- Improved Road Safety
- Cost Effective Infrastructure Management

---

Limitations

- Depends on Camera Quality
- GPS Accuracy Varies by Device
- Requires Internet Connectivity
- Model Accuracy Depends on Training Dataset
- Poor Lighting Conditions May Affect Detection

---

Applications

- Smart Cities
- Municipal Corporations
- Road Maintenance Departments
- Highway Authorities
- Infrastructure Monitoring Systems
- Public Safety Projects

---

Conclusion

The AI-Powered Pothole Detection and Reporting System demonstrates how computer vision, machine learning, GPS technology, and web applications can be combined to improve road infrastructure monitoring. By automating pothole detection and report generation, the system enables faster maintenance response, enhances public safety, reduces road-related accidents, and provides a scalable foundation for future smart-city applications.
