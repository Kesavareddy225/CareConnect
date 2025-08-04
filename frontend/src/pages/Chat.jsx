import React, { useState } from 'react';
import axios from '../axiosConfig';
import { useNavigate } from 'react-router-dom';

const Chat = () => {
  const [message, setMessage] = useState('');
  const [chatHistory, setChatHistory] = useState([]);
  const navigate = useNavigate();

  const handleSend = async () => {
    if (!message.trim()) return;

    try {
      const res = await axios.post('/chat', { message });
      setChatHistory([...chatHistory, { user: message, bot: res.data.response }]);
      setMessage('');
    } catch (err) {
      alert("Session expired. Please log in again.");
      navigate('/');
    }
  };

  const handleLogout = async () => {
    try {
      await axios.post('/logout');
      alert("Logged out successfully");
      navigate('/');
    } catch (err) {
      alert("Logout failed");
    }
  };

  return (
    <div className="container">
      <h2 style={{ textAlign: 'center' }}>NGO Chatbot</h2>

      <div className="chat-history">
        {chatHistory.map((msg, idx) => (
          <div key={idx} style={{ marginBottom: '1rem' }}>
            <p><strong>You:</strong> {msg.user}</p>
            <p><strong>Bot:</strong> {msg.bot}</p>
            <hr />
          </div>
        ))}
      </div>

      <input
        type="text"
        placeholder="Type your message..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />

      <button onClick={handleSend}>Send</button>

      <button className="logout-btn" onClick={handleLogout}>Logout</button>
    </div>
  );
};

export default Chat;
