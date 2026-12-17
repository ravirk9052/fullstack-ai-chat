import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

type ChatMessageProps = {
  message: string;
  sender: "user" | "ai";
};

function ChatMessage({ message, sender }: ChatMessageProps) {
  return (
    <div className={`message ${sender}`}>
      <strong>{sender === "user" ? "You" : "AI Assistant"}</strong>
     <div className="message-content">
        {sender === "ai" ? (
          <ReactMarkdown remarkPlugins={[remarkGfm]}>
            {message}
          </ReactMarkdown>
        ) : (
          <p>{message}</p>
        )}
      </div>
    </div>
  );
}

export default ChatMessage;