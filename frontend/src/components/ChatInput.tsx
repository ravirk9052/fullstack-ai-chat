import { useState } from "react";

type ChatInputProps = {
  onSend: (message: string) => void;
  disabled?: boolean;
};

function ChatInput({ onSend, disabled = false }: ChatInputProps) {
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (!input.trim() || disabled) return;

    onSend(input.trim());
    setInput("");
  };

  return (
    <div className="chat-input">
      <input
        type="text"
        placeholder="Ask me anything..."
        value={input}
        disabled={disabled}
        onChange={(e) => setInput(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter") handleSend();
        }}
      />

      <button onClick={handleSend} disabled={disabled}>
        {disabled ? "Sending..." : "Send"}
      </button>
    </div>
  );
}

export default ChatInput;