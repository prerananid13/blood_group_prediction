from flask import Flask, request, jsonify, render_template, redirect, url_for, flash, session
from PIL import Image
import os
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from flask_wtf import Form
import logging
from dotenv import load_dotenv
from gradio_client import Client

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)

# Gradio Backend Configuration - Use main space URL (more stable than replicas)
GRADIO_API_URL = os.environ.get('GRADIO_API_URL', 'YOUR_URL_PRIVATE_HF_SPACE')

# Blood group classes
blood_groups = ['A+', 'A-', 'AB+', 'AB-', 'B+', 'B-', 'O+', 'O-']

def predict_blood_group_gradio(image_file):
    """
    Predict blood group using Gradio client with proper file handling
    """
    import tempfile
    import os
    
    temp_file_path = None
    try:
        logging.info(f"Initializing Gradio client for: {GRADIO_API_URL}")
        
        # Initialize Gradio client
        client = Client(GRADIO_API_URL)
        
        logging.info(f"Client initialized successfully. Processing uploaded image")
        
        # Create a temporary file for the image
        with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as temp_file:
            temp_file_path = temp_file.name
            
            # Convert uploaded file to PIL Image and save as PNG
            pil_image = Image.open(image_file)
            
            # Convert to RGB if needed (handles RGBA, grayscale, etc.)
            if pil_image.mode != 'RGB':
                pil_image = pil_image.convert('RGB')
            
            # Save to temporary file as PNG
            pil_image.save(temp_file_path, 'PNG')
            logging.info(f"Image saved to temp file: {temp_file_path}")
        
        # Try using handle_file first, fallback to direct path
        try:
            from gradio_client import handle_file
            file_input = handle_file(temp_file_path)
            logging.info("Using handle_file for file input")
        except ImportError:
            # Fallback to direct file path
            file_input = temp_file_path
            logging.info("Using direct file path for file input")
        
        # Send the file to Gradio API
        result = client.predict(
            file_input,
            api_name="/predict"
        )
        
        logging.info(f"Gradio API Response: {result}")
        
        # Parse the result tuple (blood_group, confidence)
        if isinstance(result, tuple) and len(result) >= 2:
            blood_group = result[0]  # First output: blood group
            confidence_str = result[1]  # Second output: confidence
            
            # Parse confidence percentage
            try:
                if '%' in confidence_str:
                    confidence = float(confidence_str.strip('%')) / 100
                else:
                    confidence = float(confidence_str) if confidence_str else 0.0
            except:
                confidence = 0.0
            
            logging.info(f"Parsed result: {blood_group}, {confidence:.2%}")
            return blood_group, confidence
        else:
            logging.error(f"Unexpected response format: {result}")
            return None, None
            
    except Exception as e:
        logging.error(f"Error calling Gradio API: {str(e)}", exc_info=True)
        return None, None
    finally:
        # Clean up temporary file
        if temp_file_path and os.path.exists(temp_file_path):
            try:
                os.remove(temp_file_path)
                logging.info(f"Cleaned up temp file: {temp_file_path}")
            except Exception as e:
                logging.warning(f"Failed to clean up temp file: {e}")

app = Flask(__name__, template_folder='templates', static_folder='static', static_url_path='/static')
app.secret_key = os.environ.get('SECRET_KEY', 'your_secret_key_change_in_production')

# Configure upload folder
UPLOAD_FOLDER = 'static/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create upload directory
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Database connection with better path handling
def get_db_connection():
    db_path = os.path.join(os.path.dirname(__file__), 'users.db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

# Create users table if not exists
def init_db():
    with get_db_connection() as conn:
        conn.execute(
            'CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, fullname TEXT, email TEXT UNIQUE, username TEXT UNIQUE, password TEXT)')
        conn.commit()

init_db()

# Predict blood group route
@app.route('/predict', methods=['POST'])
def predict():
    logging.info("Prediction route called")
    
    if 'file' not in request.files:
        logging.error("No file in request")
        return jsonify({'error': 'No file part'})

    file = request.files['file']
    logging.info(f"Received file: {file.filename}")

    if file.filename == '':
        logging.error("Empty filename")
        return jsonify({'error': 'No selected file'})

    if file:
        try:
            # Basic file validation - check if it's an image
            try:
                # Reset file pointer to beginning
                file.seek(0)
                # Try to open as image to validate
                test_image = Image.open(file)
                logging.info(f"Valid image detected: {test_image.size}, mode: {test_image.mode}")
                # Reset file pointer for the prediction function
                file.seek(0)
            except Exception as img_error:
                logging.error(f"Invalid image file: {img_error}")
                return jsonify({'error': 'Invalid image file. Please upload a valid image.'})

            # Use Gradio backend API for prediction
            logging.info("Calling Gradio backend API for prediction")
            predicted_group_name, confidence = predict_blood_group_gradio(file)
            
            if predicted_group_name is None:
                return jsonify({'error': 'Prediction service unavailable. Please try again.'})
            
            logging.info(f"Prediction completed: {predicted_group_name} with confidence {confidence:.2%}")

            return render_template('result.html', 
                                 blood_group=predicted_group_name)
        
        except Exception as e:
            logging.error(f"Prediction error: {e}")
            return jsonify({'error': 'Error processing image. Please try again.'})

# Routes for different pages
@app.route('/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'backend': 'gradio_client',
        'gradio_url': GRADIO_API_URL,
        'api_configured': bool(GRADIO_API_URL and 'hf.space' in GRADIO_API_URL),
        'upload_folder': app.config['UPLOAD_FOLDER']
    })

@app.route('/')
def index():
    return render_template('Index.html')
@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/Accurancy')
def Accurancy():
    return render_template('chart.html')


@app.route('/team')
def team():
    return render_template('team.html')
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            # flash('Login successful!', 'success')
            return redirect(url_for('predict_blood_group'))  # Or redirect to profile
        else:
            flash('Invalid username or password!', 'error')
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        fullname = request.form['fullname']
        email = request.form['email']
        username = request.form['username']
        password = request.form['password']
        confirmpassword = request.form['confirmpassword']

        if password != confirmpassword:
            flash('Passwords do not match!', 'error')
            return redirect(url_for('signup'))

        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')

        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('INSERT INTO users (fullname, email, username, password) VALUES (?, ?, ?, ?)',
                           (fullname, email, username, hashed_password))
            conn.commit()
            flash('Account created successfully!', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists!', 'error')
        finally:
            conn.close()
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))


import logging

# Set up basic logging configuration
logging.basicConfig(level=logging.DEBUG)


@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        flash('Please log in to access your profile.', 'error')
        return redirect(url_for('login'))

    conn = get_db_connection()
    user_id = session['user_id']

    # Check if the connection is valid
    if conn is None:
        logging.error("Database connection failed!")
        flash('Database connection failed!', 'error')
        return redirect(url_for('login'))

    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()

    if user is None:
        logging.error(f"No user found with id {user_id}")
        flash('User not found.', 'error')
        return redirect(url_for('login'))

    if request.method == 'POST':
        fullname = request.form['fullname']
        email = request.form['email']
        username = request.form['username']

        # Log the received form data for debugging
        logging.debug(f"Received data: fullname={fullname}, email={email}, username={username}")

        # Validate form data (add more validation as needed)
        if not fullname or not email or not username:
            flash('All fields are required.', 'error')
            return redirect(url_for('profile'))

        try:
            # Update the database with the new information
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE users SET fullname = ?, email = ?, username = ? WHERE id = ?
            ''', (fullname, email, username, user_id))
            conn.commit()
            conn.close()
            flash('Profile updated successfully!', 'success')
            return redirect(url_for('profile'))
        except Exception as e:
            logging.error(f"Error updating profile: {e}")
            flash('An error occurred while updating your profile. Please try again.', 'error')
            return redirect(url_for('profile'))

    return render_template('profile.html', user=user)

@app.route('/portfolio_details')
def portfolio_details():
    return render_template('portfolio-details.html')

	

@app.route('/predict_blood_group')
def predict_blood_group():
    if 'user_id' not in session:
        flash('Please log in to access this page.', 'error')
        return redirect(url_for('login'))
    return render_template('login2.html')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
