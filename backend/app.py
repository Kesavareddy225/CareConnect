from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_cors import CORS

# Local modules
from models import db, User
from auth import auth as auth_blueprint
from chat import chat as chat_blueprint

# Initialize Flask app
app = Flask(__name__)

# Secret key for session cookies
app.config['SECRET_KEY'] = 'super-secret-key'

# SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Enable cross-origin requests with credentials
CORS(app, supports_credentials=True)

# Initialize database
db.init_app(app)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'  # Redirect route if not logged in

# Load user from session
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Register blueprints (routes)

app.register_blueprint(auth_blueprint, url_prefix='/')
app.register_blueprint(chat_blueprint, url_prefix='/')

# Create tables (optional for development)


# Run the app
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)

