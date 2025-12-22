import React, { useState } from 'react';

export default function AIChat() {
  const [open, setOpen] = useState(false);

  return (
    <>
      <div
        className="ai-chat-button"
        onClick={() => setOpen(!open)}
      >
        🤖
      </div>

      {open && (
        <div className="ai-chat-box">
          <div className="ai-chat-header">
            AI Assistant
          </div>

          <div className="ai-chat-messages">
            <p><b>AI:</b> Ask me anything about Robotics 🤖</p>
          </div>

          <div className="ai-chat-input">
            <input placeholder="Ask about chapters..." />
            <button>Send</button>
          </div>
        </div>
      )}
    </>
  );
}
