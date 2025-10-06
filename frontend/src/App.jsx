import { useState } from 'react';
import './App.css';

function App() {
  const [messages, setMessages] = useState([
    { sender: 'bot', text: 'Hi! I am your Task Agent. What tasks do you want to work on?' }
  ]);
  const [input, setInput] = useState('');

  const sendMessage = async () => {
    if (!input.trim()) return;

    // Add user message
    setMessages(prev => [...prev, { sender: 'user', text: input }]);
    const userMessage = input;
    setInput('');

    // Call backend API
    try {
      const res = await fetch('http://127.0.0.1:5000/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: userMessage }),
      });
      const data = await res.json();
      setMessages(prev => [...prev, { sender: 'bot', text: data.reply }]);
    } catch (err) {
      setMessages(prev => [...prev, { sender: 'bot', text: `[ERROR] ${err.message}` }]);
    }
  };

  const handleKey = (e) => {
    if (e.key === 'Enter') sendMessage();
  };

  return (
    <div style={{ 
      width: '100vw',             // full screen width
      minHeight: '100vh',         // full height
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      justifyContent: 'flex-start',
      fontFamily: 'sans-serif',
      padding: '20px',
      boxSizing: 'border-box',
      backgroundColor: '#121212'  // dark background
    }}>
      <h2 style={{ textAlign: 'center', color: '#fff', marginBottom: 20 }}>Task Agent Chat</h2>
      
      <div style={{ 
        border: '1px solid #444', 
        padding: 10, 
        minHeight: 500, 
        width: '90vw',             // almost full width
        maxWidth: 1200, 
        backgroundColor: '#1a1a1a', 
        color: '#fff', 
        borderRadius: 8,
        overflowY: 'auto',
        marginBottom: 10
      }}>
        {messages.map((msg, idx) => (
          <div key={idx} style={{ 
            textAlign: msg.sender === 'bot' ? 'left' : 'right', 
            margin: '5px 0'
          }}>
            <div style={{ 
              display: 'inline-block',
              background: msg.sender === 'bot' ? '#333' : '#007acc',
              color: '#fff',
              padding: '8px 12px',
              borderRadius: 15,
              maxWidth: '80%',
              whiteSpace: 'pre-wrap',
              wordBreak: 'break-word'
            }}>
              {msg.text.startsWith('```') ? (
                <pre style={{ margin: 0, fontFamily: 'monospace', background: 'transparent' }}>
                  {msg.text.replace(/```[a-z]*/g, '')}  {/* remove ```jsx or ``` */}
                </pre>
              ) : (
                msg.text
              )}
            </div>
          </div>
        ))}
      </div>

      <div style={{ display: 'flex', width: '90vw', maxWidth: 1200 }}>
        <input
          type="text"
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={handleKey}
          placeholder="Type your task..."
          style={{ 
            flex: 1, 
            padding: 12, 
            borderRadius: 5, 
            border: '1px solid #ccc',
            fontSize: 16
          }}
        />
        <button 
          onClick={sendMessage} 
          style={{ 
            padding: '12px 20px', 
            marginLeft: 10, 
            borderRadius: 5, 
            border: 'none', 
            backgroundColor: '#007acc', 
            color: '#fff',
            fontSize: 16,
            cursor: 'pointer'
          }}
        >
          Send
        </button>
      </div>
    </div>
  );
}

export default App;
