import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json",
  },
});

export const sendMessage = async (message: string, sessionId: string) => {
  const response = await API.post("/chat/", {
    message: message,
    session_id: sessionId
  });

  return response.data;
};

export const getChatHistory = async (sessionId: string) => {
  const response = await API.get("/chat/history", {
    params: { session_id: sessionId },
  });

  return response.data.messages;
};


export const streamMessage = async (
  message: string,
  sessionId: string,
  onChunk: (chunk: string) => void
) => {
  const response = await fetch(
    "http://127.0.0.1:8000/chat/stream",
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        message,
        session_id: sessionId,
      }),
    }
  );

  if (!response.ok) {
    throw new Error("Streaming request failed");
  }

  if (!response.body) {
    throw new Error("Streaming response is unavailable");
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();

  try {
    while (true) {
      const { done, value } = await reader.read();

      if (done) break;

      const chunk = decoder.decode(value, { stream: true });
      onChunk(chunk);
    }

    const remaining = decoder.decode();
    if (remaining) onChunk(remaining);

  } finally {
    reader.releaseLock();
  }
};


export const uploadDocument = async (
  file: File,
  sessionId: string
) => {
  const formData = new FormData();

  formData.append("file", file);
  formData.append("session_id", sessionId);

  const response = await fetch(
    "http://127.0.0.1:8000/documents/upload",
    {
      method: "POST",
      body: formData,
    }
  );

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "PDF upload failed");
  }

  return await response.json();
};

export const streamRagMessage = async (
  message: string,
  sessionId: string,
  onChunk: (chunk: string) => void
) => {
  const response = await fetch(
    "http://127.0.0.1:8000/chat/rag/stream",
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        message,
        session_id: sessionId,
      }),
    }
  );

  if (!response.ok) {
    throw new Error("RAG streaming request failed");
  }

  if (!response.body) {
    throw new Error("Streaming response is unavailable");
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();

  try {
    while (true) {
      const { done, value } = await reader.read();

      if (done) break;

      const chunk = decoder.decode(value, { stream: true });

      onChunk(chunk);
    }

    const remaining = decoder.decode();

    if (remaining) {
      onChunk(remaining);
    }
  } finally {
    reader.releaseLock();
  }
};
