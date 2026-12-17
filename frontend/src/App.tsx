
import { useState, useEffect } from "react";
import ChatMessage from "./components/ChatMessage";
import ChatInput from "./components/ChatInput";
import {
  streamMessage,
  streamRagMessage,
  getChatHistory,
  uploadDocument,
} from "./services/ChatService";
import "./App.css";

type Message = {
  id: number;
  message: string;
  sender: "user" | "ai";
};

function App() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [sessionId] = useState(() => {
    let id = localStorage.getItem("chat_session_id");

    if (!id) {
      id = crypto.randomUUID();
      localStorage.setItem("chat_session_id", id);
    }

    return id;
  });

  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [documentUploaded, setDocumentUploaded] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [ragMode, setRagMode] = useState(false);
  const [uploadStatus, setUploadStatus] = useState("");

  useEffect(() => {
    const loadHistory = async () => {
      try {
        const history = await getChatHistory(sessionId);

        const formattedMessages = history.map(
          (item: any, index: number) => ({
            id: index + 1,
            message: item.content,
            sender: item.role === "user" ? "user" : "ai",
          })
        );

        setMessages(formattedMessages);
      } catch (error) {
        console.error("Unable to load chat history:", error);
      }
    };

    loadHistory();
  }, [sessionId]);

  const handleFileChange = (
    event: React.ChangeEvent<HTMLInputElement>
  ) => {
    const file = event.target.files?.[0];

    if (!file) return;

    if (!file.name.toLowerCase().endsWith(".pdf")) {
      setError("Please select a PDF file.");
      setSelectedFile(null);
      return;
    }

    if (file.size > 10 * 1024 * 1024) {
      setError("PDF size cannot exceed 10 MB.");
      setSelectedFile(null);
      return;
    }

    setSelectedFile(file);
    setDocumentUploaded(false);
    setUploadStatus("");
    setError("");
  };

  const handleUpload = async () => {
    if (!selectedFile) {
      setError("Please select a PDF file first.");
      return;
    }

    setUploading(true);
    setError("");
    setUploadStatus("");

    try {
      const result = await uploadDocument(selectedFile, sessionId);

      setDocumentUploaded(true);
      setUploadStatus(
        `${result.filename} uploaded successfully (${result.total_chunks} chunks).`
      );
    } catch (err) {
      console.error("PDF Upload Error:", err);
      setError(
        err instanceof Error ? err.message : "PDF upload failed."
      );
    } finally {
      setUploading(false);
    }
  };

  const handleSend = async (message: string) => {
    if (ragMode && !documentUploaded) {
      setError("Please upload a PDF before asking document questions.");
      return;
    }

    const userMessage: Message = {
      id: Date.now(),
      message,
      sender: "user",
    };

    const aiMessageId = Date.now() + 1;

    const aiMessage: Message = {
      id: aiMessageId,
      message: "",
      sender: "ai",
    };

    setMessages((prev) => [...prev, userMessage, aiMessage]);

    setLoading(true);
    setError("");

    try {
      const streamFunction = ragMode
        ? streamRagMessage
        : streamMessage;

      await streamFunction(
        message,
        sessionId,
        (chunk) => {
          if (chunk.includes("[ERROR]")) {
            throw new Error("AI streaming failed");
          }

          setMessages((prev) =>
            prev.map((msg) =>
              msg.id === aiMessageId
                ? { ...msg, message: msg.message + chunk }
                : msg
            )
          );
        }
      );
    } catch (err) {
      console.error("Streaming Error:", err);
      setError("Unable to generate response. Please try again.");

      setMessages((prev) =>
        prev.filter((msg) => msg.id !== aiMessageId)
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <h1>AI Chat Application</h1>

      <div className="chat-container">

        <div className="rag-controls">
          <label>
            <input
              type="checkbox"
              checked={ragMode}
              onChange={(event) => setRagMode(event.target.checked)}
            />
            Chat with PDF
          </label>

          <div className="upload-controls">
            <input
              type="file"
              accept=".pdf,application/pdf"
              onChange={handleFileChange}
              disabled={uploading || loading}
            />

            <button
              onClick={handleUpload}
              disabled={!selectedFile || uploading || loading}
            >
              {uploading ? "Uploading..." : "Upload PDF"}
            </button>
          </div>

          {uploadStatus && (
            <p className="success">{uploadStatus}</p>
          )}

          {ragMode && !documentUploaded && (
            <p>Please upload a PDF to start document chat.</p>
          )}
        </div>

        <div className="messages">
          {messages.map((msg) => (
            <ChatMessage
              key={msg.id}
              message={msg.message}
              sender={msg.sender}
            />
          ))}

          {loading && (
            <p className="loading">AI is processing...</p>
          )}

          {error && (
            <p className="error">{error}</p>
          )}
        </div>

        <ChatInput
          onSend={handleSend}
          disabled={loading || (ragMode && !documentUploaded)}
        />
      </div>
    </div>
  );
}

export default App;
