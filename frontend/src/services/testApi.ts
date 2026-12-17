import { sendMessage } from "./ChatService";

async function testConnection() {
  try {
    const result = await sendMessage("Hello from React!");

    console.log("Backend response:", result);
  } catch (error) {
    console.error("API connection failed:", error);
  }
}

testConnection();