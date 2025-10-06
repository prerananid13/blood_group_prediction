# Blood Group Prediction Using Fingerprints 🩸👆

![Project Banner](static/img/archi1.jpg)

## 📋 Overview

This project implements a revolutionary **non-invasive blood group detection system** using fingerprint patterns and deep learning. The system analyzes unique fingerprint characteristics to predict ABO and Rh blood group classifications with **95.5% accuracy**.

### 🎯 Key Features
- **Non-invasive**: No blood samples required
- **Fast**: Instant results within seconds
- **Accurate**: 95.5% accuracy
- **Comprehensive**: Detects all 8 blood group types (A+, A-, B+, B-, AB+, AB-, O+, O-)
- **Web-based**: Accessible through any modern browser
- **Secure**: User authentication and session management

---

## 🏗️ Architecture

### Two-Tier Architecture:
1. **Frontend**: Flask web application (this folder)
2. **Backend**: Gradio ML service on Hugging Face Spaces

```
┌─────────────────┐    HTTP API     ┌─────────────────┐
│   Flask App     │ ──────────────→ │  Gradio Backend │
│   (Railway)     │                 │  (HF Spaces)    │
│                 │ ←────────────── │                 │
│ • User Interface│                 │ • ML Model      │
│ • Authentication│                 │ • Prediction    │
│ • File Upload   │                 │ • ResNet50      │
└─────────────────┘                 └─────────────────┘
```

---

## 🧠 Machine Learning Model

### Model Details:
- **Architecture**: ResNet50 (Transfer Learning)
- **Dataset**: 6,000 fingerprint images
- **Classes**: 8 blood group types
- **Training**: 20 epochs with Adam optimizer
- **Accuracy**: 95.5% test accuracy
- **Input Size**: 256×256 RGB images
- **Preprocessing**: ResNet50 preprocessing function

### Training Metrics:
- **Training Loss**: 1.5054 → 0.2858 (81% reduction)
- **Validation Loss**: 0.8991 → 0.4660 (48% reduction)
- **Test Loss**: 0.58375
- **Training Time**: ~90 minutes (20 epochs)

---

## 🚀 Deployment

### Frontend (Flask App)
- **Platform**: Railway
- **URL**: YOUR_URL
- **Framework**: Flask 2.3.3
- **Features**: User auth, file upload, result display

### Backend (ML Service)
- **Platform**: Hugging Face Spaces
- **URL**: YOUR_URL
- **Framework**: Gradio
- **Model**: ResNet50-based blood group classifier

---

## 🛠️ Tech Stack

### Frontend Technologies:
- **Python 3.x**
- **Flask 2.3.3** - Web framework
- **Bootstrap 5** - UI framework
- **SQLite** - User database
- **Gunicorn** - WSGI server
- **Pillow** - Image processing
- **gradio-client** - ML API communication

### Backend Technologies:
- **TensorFlow/Keras** - Deep learning framework
- **ResNet50** - Pre-trained CNN model
- **Gradio** - ML web interface
- **NumPy** - Numerical computing
- **PIL** - Image processing

### Deployment:
- **Railway** - Frontend hosting
- **Hugging Face Spaces** - ML model hosting
- **Git** - Version control

---

## 📁 Project Structure

```
frontend/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── Procfile              # Railway deployment config
├── railway.json          # Railway configuration
├── DEPLOYMENT_GUIDE.md   # Deployment instructions
├── Resnet.ipynb         # Model training notebook
├── static/              # Static assets
│   ├── css/            # Stylesheets
│   ├── js/             # JavaScript files
│   ├── img/            # Images and plots
│   └── uploads/        # User uploaded files
├── templates/          # HTML templates
│   ├── Index.html      # Landing page
│   ├── home.html       # Home page
│   ├── about.html      # About/Methodology
│   ├── chart.html      # Accuracy charts
│   ├── login.html      # User login
│   ├── signup.html     # User registration
│   ├── profile.html    # User profile
│   ├── login2.html     # Prediction interface
│   └── result.html     # Prediction results
└── users.db           # SQLite database

gradio_backend/
├── app.py             # Gradio ML service
├── requirements.txt   # ML dependencies
├── model_blood_group_detection_resnet.h5  # Trained model
└── deploy.sh         # Deployment script
```

---

## 🔧 Installation & Setup

### Prerequisites:
- Python 3.8+
- pip package manager
- Git

### Local Development:

1. **Clone the repository:**
```bash
git clone GITHUB_REPO_LINK
cd blood-group-app-deploy/frontend
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set environment variables:**
```bash
export SECRET_KEY="your-secret-key"
export GRADIO_API_URL="YOUR_SPACES_URL"
```

4. **Run the application:**
```bash
python app.py
```

5. **Access the app:**
Open http://localhost:5000 in your browser

---

## 🧪 Usage

### For End Users:

1. **Register/Login**: Create an account or login
2. **Navigate to Predict**: Go to the prediction page
3. **Upload Image**: Select a fingerprint image file
4. **Get Results**: View predicted blood group and confidence

### Supported Image Formats:
- PNG, JPG, JPEG, BMP
- Recommended: Clear fingerprint images
- Size: Any (auto-resized to 256×256)

---

## 📊 Performance Metrics

### Model Performance:
| Metric | Value |
|--------|-------|
|  Accuracy | 95.5% |
| Training Loss | 0.2858 |
| Validation Loss | 0.4660 |
| Test Loss | 0.58375 |
| Training Time | ~90 minutes |
| Epochs | 20 |

### System Performance:
- **Response Time**: < 5 seconds
- **Uptime**: 99%+ (Railway/HF Spaces)
- **Concurrent Users**: Scalable
- **File Size Limit**: 16MB

---

## 🔐 Security Features

- **User Authentication**: Secure login/registration
- **Password Hashing**: PBKDF2 SHA-256
- **Session Management**: Flask sessions
- **File Validation**: Image format checking
- **SQL Injection Protection**: Parameterized queries
- **HTTPS**: Secure data transmission

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👥 Team

**Students from BGSCET (BGS College Of Engineering And Technology)**

- Project Development
- Model Training
- Web Development
- Deployment & Testing

---

## 🙏 Acknowledgments

- **ResNet50**: Pre-trained model from TensorFlow/Keras
- **Hugging Face**: ML model hosting platform
- **Railway**: Web application hosting
- **Bootstrap**: UI framework
- **Flask**: Web framework

---

## 📞 Support

For support, email your-email@example.com or create an issue in this repository.

---

## 🔗 Links

- **Live Application**: YOUR_URL
- **ML Backend**: YOUR_URL
- **GitHub Repository**: YOUR_URL
- **Documentation**: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)

---

*Made with ❤️ by BGSCET Students*