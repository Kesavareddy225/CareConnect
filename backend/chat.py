from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from models import FAQ, ChatHistory, db

chat = Blueprint('chat', __name__)

@chat.route('/chat', methods=['POST'])
@login_required
def chatbot():
    user_msg = request.json['message'].lower()

    # Look for a match in FAQ table (case-insensitive)
    faq = FAQ.query.filter(FAQ.question.ilike(f"%{user_msg}%")).first()

    if faq:
        response = faq.answer
    else:
        response = "Sorry, I didn't understand that. Try asking in simpler words."

    # Save chat to history
    new_chat = ChatHistory(user_id=current_user.id, message=user_msg, response=response)
    db.session.add(new_chat)
    db.session.commit()

    return jsonify({"response": response})
