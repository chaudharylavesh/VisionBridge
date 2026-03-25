"""
VisionBridge 2026: AI-Powered Slack Accessibility Assistant
Created to help visually impaired users by providing detailed image 
descriptions and high-precision OCR directly within Slack threads.
"""

import os
import requests
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from google import genai
from google.genai import types

# Load configuration from environment variables for security
load_dotenv()
SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN")
SLACK_APP_TOKEN = os.environ.get("SLACK_APP_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

# Safety check: Ensure all required keys are present
if not all([SLACK_BOT_TOKEN, SLACK_APP_TOKEN, GEMINI_API_KEY]):
    print("❌ ERROR: Missing credentials. Please check your .env file.")
    exit()

# Initialize Slack and Gemini 2.5 Flash clients
app = App(token=SLACK_BOT_TOKEN)
gemini_client = genai.Client(api_key=GEMINI_API_KEY)

def send_long_message(client, channel, thread_ts, title, content):
    """
    Splits long AI responses into 2800-character chunks to stay 
    within Slack's 3000-character block limit.
    """
    safe_limit = 2800
    parts = [content[i : i + safe_limit] for i in range(0, len(content), safe_limit)]
    
    for idx, chunk in enumerate(parts):
        header = f"*{title} (Part {idx+1}):*" if len(parts) > 1 else f"*{title}:*"
        client.chat_postMessage(
            channel=channel,
            thread_ts=thread_ts,
            text=title, # Notification fallback
            blocks=[{
                "type": "section",
                "text": {"type": "mrkdwn", "text": f"{header}\n\n{chunk}"}
            }]
        )

@app.event("message")
def detect_image_upload(event, say):
    """Listens for image uploads and offers accessibility options."""
    files = event.get("files")
    if files and event.get("subtype") != "bot_message":
        for file in files:
            if file["mimetype"].startswith("image/"):
                # Use Block Kit to provide a clear, interactive UI
                say(
                    blocks=[
                        {
                            "type": "section",
                            "text": {"type": "mrkdwn", "text": "📸 *New image.* How can I assist with accessibility?"}
                        },
                        {
                            "type": "actions",
                            "elements": [
                                {
                                    "type": "button",
                                    "text": {"type": "plain_text", "text": "Describe Image"},
                                    "action_id": "mode_description",
                                    "value": file["id"],
                                    "style": "primary"
                                },
                                {
                                    "type": "button",
                                    "text": {"type": "plain_text", "text": "Extract Text (OCR)"},
                                    "action_id": "mode_ocr",
                                    "value": file["id"]
                                }
                            ]
                        }
                    ],
                    thread_ts=event["ts"]
                )

@app.action("mode_description")
def handle_description(ack, body, client, say):
    ack()
    run_vision_ai(body, client, say, "description")

@app.action("mode_ocr")
def handle_ocr(ack, body, client, say):
    ack()
    run_vision_ai(body, client, say, "ocr")

def run_vision_ai(body, client, say, mode):
    """Downloads the image and processes it through Gemini 2.5 Flash."""
    file_id = body["actions"][0]["value"]
    thread_ts = body["container"]["thread_ts"]
    channel = body["channel"]["id"]
    
    say(text="⌛ _Working on it..._", thread_ts=thread_ts)
    
    try:
        # Step 1: Authenticated download from Slack's private URL
        file_data = client.files_info(file=file_id)
        img_bytes = requests.get(
            file_data["file"]["url_private"], 
            headers={"Authorization": f"Bearer {SLACK_BOT_TOKEN}"}
        ).content
        
        # Step 2: Configure AI instructions based on the user's choice
        if mode == "ocr":
            label, prompt = "📄 Extracted Text", "Extract all text from this image exactly. Use lists for clarity."
        else:
            label, prompt = "👁️ AI Description", "Describe this image for a blind person. Focus on layout and context."

        # Step 3: Call the vision model
        response = gemini_client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=[prompt, types.Part.from_bytes(data=img_bytes, mime_type="image/jpeg")]
        )
        
        # Step 4: Deliver the response
        send_long_message(client, channel, thread_ts, label, response.text)

    except Exception as error:
        print(f"Error during AI processing: {error}")
        say(text="⚠️ I hit a snag. Please try again in a moment.", thread_ts=thread_ts)

if __name__ == "__main__":
    print("⚡ VisionBridge is active. Waiting for images...")
    SocketModeHandler(app, SLACK_APP_TOKEN).start()