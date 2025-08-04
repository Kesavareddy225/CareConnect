from app import app, db
from models import FAQ

faq_data = [
    ("how to sign up", "Click the Sign Up button at the top right and fill in your details."),
    ("how to reset password", "Click 'Forgot Password' on the login page to reset your password via email."),
    ("how to login", "Go to the Login page and enter your registered email and password."),
    ("how to delete my account", "Please contact support if you'd like to permanently delete your account."),
    ("is this service free", "We offer both free and premium plans depending on your needs."),
    ("do you have a mobile app", "Yes, our app is available on both Android and iOS platforms."),
    ("how to update my profile", "Go to your dashboard, click Settings, and then Edit Profile."),
    ("how to contact support", "You can reach our support team via live chat or email us at support@example.com."),
    ("what is your privacy policy", "You can read our full privacy policy at the bottom of the website."),
    ("how to change language", "Go to Settings → Language and choose your preferred language."),
    ("how to report a bug", "Click on the 'Report a Bug' option in the Help section or email support."),
    ("what browsers are supported", "We support Chrome, Firefox, Edge, Safari, and Opera."),
    ("can I cancel my subscription", "Yes, go to Billing → Manage Subscription → Cancel."),
    ("how to upgrade my plan", "Visit the Pricing section and select your desired plan."),
    ("what payment methods are accepted", "We accept UPI, credit/debit cards, PayPal, and net banking."),
    ("is my data safe", "Yes, your data is encrypted and stored securely as per industry standards."),
    ("where are you located", "Our headquarters is in Pune, India, but we operate globally."),
    ("can I use this service internationally", "Yes, our services are available to users worldwide."),
    ("how do I submit feedback", "Go to the Feedback page or use the feedback form in your dashboard."),
    ("how often do you update the system", "We release updates and improvements every 2–4 weeks.")
]


with app.app_context():
    for question, answer in faq_data:
        exists = FAQ.query.filter_by(question=question).first()
        if not exists:
            db.session.add(FAQ(question=question, answer=answer))
    db.session.commit()
    print("FAQs inserted.")
