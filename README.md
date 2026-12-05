# 🌱 KrishiLens AI
### AI-Powered Crop Leaf Disease Detection and Recommendation System

KrishiLens AI is an intelligent, web-based agricultural assistance system designed to detect crop leaf diseases using Deep Learning and provide disease-specific crop management recommendations.

The system uses Machine Learning and Computer Vision to analyze uploaded leaf images and identify possible diseases in **Tomato, Potato, Banana, and Cotton** crops. It provides users with an accessible platform to understand crop health conditions and explore relevant recommendations.

## 📌 Project Overview

Agriculture plays a vital role in the economy, and crop diseases can significantly affect productivity and crop quality. Identifying diseases at an early stage can help farmers take appropriate preventive and management measures.

KrishiLens AI aims to simplify the initial identification process through an AI-powered web application. Users can upload crop leaf images, receive disease predictions, and access relevant recommendations.

## ✨ Key Features

- **AI-Based Disease Detection:** Analyzes uploaded crop leaf images using Deep Learning models.
- **Multi-Crop Support:** Supports Tomato, Potato, Banana, and Cotton.
- **Disease Recommendations:** Provides disease-specific crop management guidance.
- **User Authentication:** Supports user registration and login.
- **Prediction History:** Allows users to access their previous predictions.
- **Interactive Dashboard:** Provides a centralized interface for application features.
- **Feedback Module:** Allows users to submit feedback.
- **Admin Management:** Supports application data management through Django administration.

## 🌾 Supported Crops

| Crop | Disease Detection |
|---|---|
| 🍅 Tomato | Leaf disease classification |
| 🥔 Potato | Leaf disease classification |
| 🍌 Banana | Leaf disease classification |
| 🌿 Cotton | Leaf disease classification |

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| Frontend | HTML, CSS, JavaScript, Django Templates |
| Machine Learning | TensorFlow, Keras |
| Deep Learning | Convolutional Neural Networks (CNN) |
| Database | SQLite |
| Image Processing | Pillow |
| Development Environment | PyCharm, Visual Studio Code |

## 🏗️ System Architecture

KrishiLens AI follows a modular architecture in which the Django web application manages user interactions and communicates with separate Machine Learning prediction scripts.

### Application Workflow

1. User logs into the web application.
2. User selects a crop and uploads a leaf image.
3. The uploaded image is passed to the corresponding prediction workflow.
4. The trained Deep Learning model analyzes the image.
5. The predicted disease and confidence score are returned.
6. The application displays the prediction and relevant recommendations.
7. Prediction information is stored for future reference.

## 📂 Project Structure

```text
KrishiLens-AI/
│
├── 01_Backend/
│   └── KrishiLens_Backend/
│       ├── accounts/
│       ├── config/
│       ├── crops/
│       ├── manage.py
│       └── requirements.txt
│
├── 02_ML_Models/
│   └── KrishiLens_ML/
│       └── training/
│           └── Training and prediction scripts
│
├── 05_Screenshots/
│
├── .gitignore
└── README.md
```

**Note:** Trained model files (`.keras`) and datasets are not included in this GitHub repository. They must be made available separately in their configured locations to run the complete prediction workflow.

## ⚙️ Installation and Setup

### Prerequisites

- Python
- Django
- TensorFlow and Keras (for Machine Learning prediction)
- Git (optional, for cloning the repository)

### 1. Clone the Repository

```bash
git clone https://github.com/bhavika-patil/KrishiLens-AI.git
```

### 2. Navigate to the Backend Directory

```bash
cd KrishiLens-AI/01_Backend/KrishiLens_Backend
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Django Secret Key

Set the environment variable in PowerShell:

```powershell
$env:DJANGO_SECRET_KEY = "your-generated-secret-key"
```

Replace the placeholder with your own secret key. Do not publish secret keys in the repository.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```
### Download Trained Models

The trained Machine Learning models are available in the GitHub Releases section.

**Download:** https://github.com/bhavika-patil/KrishiLens-AI/releases/latest

Available models:
- `tomato_model.keras`
- `potato_model.keras`
- `banana_model.keras`
- `cotton_model.keras`

Download the required model files and place them in the configured ML model directory before running predictions.
### Machine Learning Configuration

The Machine Learning prediction workflow uses a separate Python environment with TensorFlow.

Before running predictions:

- Install the required Machine Learning dependencies.
- Make the trained model files available.
- Configure the ML Python executable and prediction script paths in the backend.
- Ensure the configured paths match the local project environment.

## 🧪 Testing

The project has been tested through application workflows and sample image predictions.

Testing activities include:

- User registration and login.
- Dashboard accessibility.
- Crop selection and image upload.
- Machine Learning prediction workflow.
- Prediction history.
- Disease recommendation display.
- Feedback functionality.

Prediction confidence scores should not be interpreted as overall model accuracy. Model performance requires a separate evaluation using an appropriate test dataset.

## 🔮 Future Enhancements

- Improve prediction performance through additional model training and validation.
- Expand support for more crops and diseases.
- Integrate weather-based crop advisory features.
- Explore soil-related crop recommendations.
- Develop a mobile-friendly application.
- Support multilingual interfaces for farmers.
- Deploy the application on a cloud platform.

## ⚠️ Disclaimer

KrishiLens AI is an academic project intended for educational and informational purposes. Its predictions and recommendations are preliminary decision-support information and should not replace professional agricultural diagnosis or expert advice.

## 👩‍💻 Developer

**Bhavika Patil**

MCA Student | Aspiring Software Developer

**Project:** KrishiLens AI  
**Domain:** Artificial Intelligence, Machine Learning and Agriculture

## 📄 License

No open-source license has been assigned to this repository yet. All rights are reserved by the project owner unless a license is added.

---

⭐ If you find this project interesting, consider starring the repository!

**Repository:** https://github.com/bhavika-patil/KrishiLens-AI
