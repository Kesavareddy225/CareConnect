import React, { useEffect, useState } from 'react';
import axios from '../axiosConfig';

const Admin = () => {
  const [question, setQuestion] = useState('');
  const [answer, setAnswer] = useState('');
  const [faqs, setFaqs] = useState([]);

  const fetchFaqs = async () => {
    const res = await axios.get('/admin/faqs');
    setFaqs(res.data);
  };

  const handleAdd = async () => {
    await axios.post('/admin/add', { question, answer });
    setQuestion('');
    setAnswer('');
    fetchFaqs();
  };

  useEffect(() => {
    fetchFaqs();
  }, []);

  return (
    <div>
      <h2>Admin Panel</h2>
      <input placeholder="Question" value={question} onChange={e => setQuestion(e.target.value)} />
      <input placeholder="Answer" value={answer} onChange={e => setAnswer(e.target.value)} />
      <button onClick={handleAdd}>Add</button>
      <ul>
        {faqs.map((faq, i) => <li key={i}>{faq.question} ➜ {faq.answer}</li>)}
      </ul>
    </div>
  );
};

export default Admin;
