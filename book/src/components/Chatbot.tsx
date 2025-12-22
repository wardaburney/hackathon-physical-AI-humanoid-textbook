import React, { useState } from "react";

export default function Chatbot() {
  const [q, setQ] = useState<string>("");
  const [a, setA] = useState<string>("");

  async function ask() {
    try {
      const res = await fetch(`http://127.0.0.1:8000/ask?q=${encodeURIComponent(q)}`);
      const data = await res.json();
      setA(data.answer);
    } catch (err) {
      setA("Backend not running!");
      console.error(err);
    }
  }

  return (
    <div
      style={{
        position: "fixed",
        bottom: 30,
        right: 30,
        width: 280,
        background: "#1E1E2F", // dark background
        color: "#00FFC6",       // neon text
        padding: "15px",
        borderRadius: "15px",
        boxShadow: "0 4px 15px rgba(0,0,0,0.3)",
        zIndex: 9999,
        fontFamily: "Arial, sans-serif",
      }}
    >
      <h4 style={{ marginTop: 0, marginBottom: 10 }}>🤖 Ask AI</h4>
      <input
        style={{
          width: "100%",
          padding: "8px",
          borderRadius: "8px",
          border: "1px solid #00FFC6",
          marginBottom: "8px",
          background: "#2C2C3E",
          color: "#fff",
        }}
        placeholder="Type your question..."
        value={q}
        onChange={(e: React.ChangeEvent<HTMLInputElement>) => setQ(e.target.value)}
      />
      <button
        onClick={ask}
        style={{
          width: "100%",
          padding: "8px",
          borderRadius: "8px",
          border: "none",
          background: "#00FFC6",
          color: "#1E1E2F",
          fontWeight: "bold",
          cursor: "pointer",
          marginBottom: "10px",
        }}
      >
        Ask
      </button>
      <div
        style={{
          background: "#2C2C3E",
          padding: "10px",
          borderRadius: "8px",
          minHeight: "50px",
          overflowY: "auto",
        }}
      >
        {a}
      </div>
    </div>
  );
}