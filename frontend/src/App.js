import "./App.css";
import { useState } from "react";
import axios from "axios";

function App() {

  // State
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [activePage, setActivePage] = useState("chat");

  // Send Message Function
  const sendMessage = async () => {

    if (!question.trim()) return;

    // Add user message
    const userMessage = {
      type: "user",
      text: question,
    };

    setMessages((prev) => [...prev, userMessage]);

    try {

      // Backend API Call
      const response = await axios.post(
        "http://127.0.0.1:8000/medical-chat",
        {
          question: question,
        }
      );

      // Add AI response
      const aiMessage = {
        type: "ai",
        text: response.data.response,
      };

      setMessages((prev) => [...prev, aiMessage]);

    } catch (error) {

      console.log("API ERROR:", error);

      const errorMessage = {
        type: "ai",
        text: "Backend connection failed.",
      };

      setMessages((prev) => [...prev, errorMessage]);
    }

    setQuestion("");
  };

  return (

    <div className="app">

      {/* Sidebar */}
      <aside className="sidebar">

        <h1 className="logo">
          MedAI Platform
        </h1>

        <div className="menu">

          <div
            className={
              activePage === "dashboard"
                ? "menu-item active"
                : "menu-item"
            }
            onClick={() => setActivePage("dashboard")}
          >
            Dashboard
          </div>

          <div
            className={
              activePage === "chat"
                ? "menu-item active"
                : "menu-item"
            }
            onClick={() => setActivePage("chat")}
          >
            AI Medical Chat
          </div>

          <div
            className={
              activePage === "symptom"
                ? "menu-item active"
                : "menu-item"
            }
            onClick={() => setActivePage("symptom")}
          >
            Symptom Checker
          </div>

          <div
            className={
              activePage === "hospital"
                ? "menu-item active"
                : "menu-item"
            }
            onClick={() => setActivePage("hospital")}
          >
            Hospital Recommendation
          </div>

          <div
            className={
              activePage === "emergency"
                ? "menu-item active"
                : "menu-item"
            }
            onClick={() => setActivePage("emergency")}
          >
            Emergency Assistant
          </div>

          <div
            className={
              activePage === "upload"
                ? "menu-item active"
                : "menu-item"
            }
            onClick={() => setActivePage("upload")}
          >
            Upload PDFs
          </div>

          <div
            className={
              activePage === "voice"
                ? "menu-item active"
                : "menu-item"
            }
            onClick={() => setActivePage("voice")}
          >
            Voice Assistant
          </div>

          <div
            className={
              activePage === "analytics"
                ? "menu-item active"
                : "menu-item"
            }
            onClick={() => setActivePage("analytics")}
          >
            Analytics Dashboard
          </div>

        </div>

        <div className="status-box">

          <h3>Emergency Status</h3>

          <p>
            AI emergency monitoring active.
          </p>

        </div>

      </aside>

      {/* Main */}
      <main className="main">

        {/* Navbar */}
        <header className="navbar">

          <div>

            <h2>
              AI Healthcare Dashboard
            </h2>

            <p>
              Intelligent medical emergency assistant system
            </p>

          </div>

          <button className="upload-btn">
            Upload PDF
          </button>

        </header>

        {/* Cards */}
        <div className="cards">

          <div className="card">
            <p>Total Hospitals</p>
            <h1>20,547</h1>
          </div>

          <div className="card">
            <p>Emergency Cases</p>
            <h1>1,245</h1>
          </div>

          <div className="card">
            <p>AI Responses</p>
            <h1>14,890</h1>
          </div>

          <div className="card">
            <p>Uploaded PDFs</p>
            <h1>325</h1>
          </div>

        </div>

        {/* Main Layout */}
        <div className="layout">

          {/* CHAT PAGE */}
          {activePage === "chat" && (

            <>
              {/* Chat */}
              <div className="chat-container">

                {/* Header */}
                <div className="chat-header">

                  <div>

                    <h2>
                      AI Medical Chat Assistant
                    </h2>

                    <p>
                      RAG-powered healthcare chatbot
                    </p>

                  </div>

                  <button className="online-btn">
                    Online
                  </button>

                </div>

                {/* Quick Actions */}
                <div className="quick-actions">

                  <button
                    onClick={() =>
                      setQuestion("How to reduce fever")
                    }
                  >
                    Fever
                  </button>

                  <button
                    onClick={() =>
                      setQuestion("Chest pain emergency help")
                    }
                  >
                    Chest Pain
                  </button>

                  <button
                    onClick={() =>
                      setQuestion("Accident first aid")
                    }
                  >
                    Accident
                  </button>

                  <button
                    onClick={() =>
                      setQuestion("Heart attack symptoms")
                    }
                  >
                    Heart Attack
                  </button>

                  <button
                    onClick={() =>
                      setQuestion("Bleeding emergency treatment")
                    }
                  >
                    Bleeding
                  </button>

                </div>

                {/* Messages */}
                <div className="chat-box">

                  {messages.map((msg, index) => (

                    <div
                      key={index}
                      className={
                        msg.type === "user"
                          ? "user-message"
                          : "ai-message"
                      }
                    >
                      {msg.text}
                    </div>

                  ))}

                </div>

                {/* Input */}
                <div className="chat-input">

                  <input
                    type="text"
                    placeholder="Ask medical question..."
                    value={question}
                    onChange={(e) =>
                      setQuestion(e.target.value)
                    }
                    onKeyDown={(e) => {
                      if (e.key === "Enter") {
                        sendMessage();
                      }
                    }}
                  />

                  <button onClick={sendMessage}>
                    Send
                  </button>

                </div>

              </div>

              {/* Right Panel */}
              <div className="right-panel">

                {/* Upload */}
                <div className="panel">

                  <h2>
                    Upload Medical PDFs
                  </h2>

                  <div className="upload-box">

                    <p>
                      Upload medical documents for RAG processing
                    </p>

                    <input
                      type="file"
                      id="pdfUpload"
                      hidden
                    />

                    <button
                      onClick={() =>
                        document
                          .getElementById("pdfUpload")
                          .click()
                      }
                    >
                      Choose PDF
                    </button>

                  </div>

                </div>

                {/* Voice */}
                <div className="panel">

                  <h2>
                    Voice Assistant
                  </h2>

                  <div className="voice-buttons">

                    <button className="listen-btn">
                      🎤 Start Listening
                    </button>

                    <button className="speak-btn">
                      🔊 Speak Response
                    </button>

                  </div>

                </div>

              </div>
            </>
          )}

          {/* HOSPITAL PAGE */}
          {activePage === "hospital" && (

            <div className="panel hospital-page">

              <h1>
                Nearby Hospitals
              </h1>

              <div className="hospital">
                <h3>Apollo Hospital</h3>
                <p>Hyderabad</p>
              </div>

              <div className="hospital">
                <h3>Yashoda Hospital</h3>
                <p>Hyderabad</p>
              </div>

              <div className="hospital">
                <h3>Care Hospital</h3>
                <p>Secunderabad</p>
              </div>

            </div>
          )}

          {/* ANALYTICS PAGE */}
          {activePage === "analytics" && (

            <div className="panel analytics-page">

              <h1>
                Analytics Dashboard
              </h1>

              <div className="analytics-item">
                <span>Emergency Requests</span>
                <span>85%</span>
              </div>

              <div className="progress">
                <div className="progress-fill fill1"></div>
              </div>

              <div className="analytics-item">
                <span>Hospital Availability</span>
                <span>72%</span>
              </div>

              <div className="progress">
                <div className="progress-fill fill2"></div>
              </div>

            </div>
          )}

        </div>

      </main>

    </div>
  );
}

export default App;