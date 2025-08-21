from fastapi import FastAPI, WebSocket
from dotenv import load_dotenv
from database import save_conversation
import openai
import os
import ghl_api

# Load environment variables (API keys, etc.)
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()

@app.websocket("/chat")
async def chat_socket(ws: WebSocket):
    await ws.accept()
    print("✅ Connection established with client")

    while True:
        try:
            # Receive user input
            user_input = await ws.receive_text()
            print(f"📥 Incoming message: {user_input}")

            # Temporary client data (to be replaced with actual integration)
            client_data = ghl_api.fetch_client_data("client_id")

            # Query OpenAI GPT model
            completion = openai.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant."},
                    {"role": "user", "content": f"Conversation: {user_input}, History: {client_data}"}
                ]
            )

            # Extract model output
            bot_reply = completion.choices[0].message.content
            print(f"🧠 AI Response: {bot_reply}")

            # Send back to the frontend
            await ws.send_text(bot_reply)

            # Store in MongoDB
            save_conversation("client_id", bot_reply)

        except Exception as err:
            import traceback
            traceback.print_exc()
            print(f"❌ WebSocket closed due to error: {err}")
            await ws.close()
            break


@app.get("/")
def health_check():
    return {"status": "LiveWire AI backend is up and running"}
