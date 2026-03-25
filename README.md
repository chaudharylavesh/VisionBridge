# 👁️ VisionBridge: AI Accessibility for Slack

VisionBridge is an open-source Slack application designed to foster an inclusive digital workspace. Using **Gemini 2.5 Flash**, it provides high-quality, real-time image descriptions and OCR for visually impaired users directly within their daily communication flow.

---

## 🚀 Features

* **Auto-Detection**: Instantly detects image uploads in any channel the bot is a member of.
* **Contextual Descriptions**: A "General Description" mode that provides spatial, color, and contextual details for blind users.
* **High-Precision OCR**: A "Read Text" mode optimized for documents, forms, and complex layouts.
* **Accessibility First**: Uses Slack's Block Kit for screen-reader-friendly navigation and structured Markdown output.
* **Chunked Delivery**: Automatically handles Slack's character limits to ensure long descriptions are never lost.

## 🛠️ Prerequisites

* Python 3.10+
* A Slack Workspace with permissions to create apps.
* [Google AI Studio API Key](https://aistudio.google.com/) (Gemini 2.5 Flash/3.0).

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/visionbridge-slack-bot.git](https://github.com/your-username/visionbridge-slack-bot.git)
   cd visionbridge-slack-bot


2 **Install dependencies:**

Bash
pip install slack_bolt google-genai requests python-dotenv


3 **Configure Environment Variables:**
Create a .env file in the root directory and add your credentials:

Code snippet
SLACK_BOT_TOKEN=xoxb-your-bot-token
SLACK_APP_TOKEN=xapp-your-socket-token
GEMINI_API_KEY=your-gemini-api-key

4 **Slack App Configuration:**

Enable Socket Mode.

Enable Interactivity.

Subscribe to Bot Events: message.channels.

Add OAuth Scopes: chat:write, files:read, and channels:history.

## 🖥️ Usage
Run the bot locally:

Bash
python app.py
Simply upload an image to a Slack channel and invite the bot (/invite @VisionBridge). Click the generated buttons to receive AI-powered accessibility support.

## 🤝 Contributing
We welcome contributions! Whether it's fixing bugs, improving AI prompts, or adding new accessibility features (like Audio/TTS), feel free to open a Pull Request.

## 📄 License
This project is licensed under the MIT License. Feel free to use, modify, and distribute it to make the world more accessible.

Built with ❤️ for a more inclusive future.