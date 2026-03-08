import os
from flask import Flask, send_from_directory
from models import db
from models import User
from signup import signup_bp
from login import login_bp
from assistant import assistant_bp
from location_routes import location_bp
from profile_routes import profile_bp # NEW

app = Flask(__name__)

# Connect to XAMPP MySQL Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:12345@localhost/agronova'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Create the uploads folder automatically if it doesn't exist
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Initialize the shared database instance with this app
db.init_app(app)

# Register the separate route files (Blueprints)
app.register_blueprint(signup_bp)
app.register_blueprint(login_bp)
app.register_blueprint(assistant_bp)
app.register_blueprint(location_bp)
app.register_blueprint(profile_bp) # NEW

# Create the database tables if they don't exist yet
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return "AgroNova Backend Running Successfully with XAMPP MySQL!"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)