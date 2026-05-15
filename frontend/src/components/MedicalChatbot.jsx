import { useState } from "react";
import axios from "axios";

function MedicalChatbot() {

    const [question, setQuestion] = useState("");
    const [messages, setMessages] = useState([]);
    const [loading, setLoading] = useState(false);

    const sendMessage = async () => {

        if (!question.trim()) return;

        const userMessage = {
            sender: "user",
            text: question
        };

        setMessages(prev => [...prev, userMessage]);

        setLoading(true);

        try {

            const response = await axios.post(
                "http://127.0.0.1:8000/chat",
                null,
                {
                    params: {
                        query: question
                    }
                }
            );

            const botMessage = {
                sender: "bot",
                text: response.data.response
            };

            setMessages(prev => [...prev, botMessage]);

        } catch (error) {

            const errorMessage = {
                sender: "bot",
                text: "Error connecting to AI backend."
            };

            setMessages(prev => [...prev, errorMessage]);
        }

        setQuestion("");
        setLoading(false);
    };

    return (

        <div style={styles.container}>

            <h1>AI Medical Assistant</h1>

            <div style={styles.chatBox}>

                {messages.map((msg, index) => (

                    <div
                        key={index}
                        style={
                            msg.sender === "user"
                                ? styles.userMessage
                                : styles.botMessage
                        }
                    >
                        {msg.text}
                    </div>

                ))}

                {loading && (

                    <div style={styles.botMessage}>
                        AI is thinking...
                    </div>

                )}

            </div>

            <div style={styles.inputContainer}>

                <input
                    type="text"
                    placeholder="Ask medical question..."
                    value={question}
                    onChange={(e) => setQuestion(e.target.value)}
                    style={styles.input}
                />

                <button
                    onClick={sendMessage}
                    style={styles.button}
                >
                    Send
                </button>

            </div>

        </div>
    );
}

const styles = {

    container: {
        width: "80%",
        margin: "auto",
        marginTop: "30px",
        fontFamily: "Arial",
        color: "white"
    },

    chatBox: {
        height: "500px",
        border: "1px solid #333",
        padding: "10px",
        overflowY: "scroll",
        backgroundColor: "#111"
    },

    userMessage: {
        backgroundColor: "#2563eb",
        padding: "10px",
        margin: "10px",
        borderRadius: "10px",
        textAlign: "right"
    },

    botMessage: {
        backgroundColor: "#1f2937",
        padding: "10px",
        margin: "10px",
        borderRadius: "10px",
        textAlign: "left"
    },

    inputContainer: {
        display: "flex",
        marginTop: "10px"
    },

    input: {
        flex: 1,
        padding: "10px",
        fontSize: "16px",
        backgroundColor: "#222",
        color: "white",
        border: "1px solid #333"
    },

    button: {
        padding: "10px 20px",
        fontSize: "16px",
        cursor: "pointer",
        backgroundColor: "#2563eb",
        color: "white",
        border: "none"
    }
};

export default MedicalChatbot;