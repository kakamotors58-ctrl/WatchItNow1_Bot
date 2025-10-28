# Telegram Video Link Sharing Bot

## Description
A simple Telegram bot that detects links sent by users and responds with the video link if available.

## Setup Instructions

1. Clone or download the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Replace `'7587446693:AAHtPGHQ12wA7QMchsJFBQ2_Iz6QFOmswxg'` in `bot.py` with your actual Telegram bot token.
4. Run the bot:
   ```bash
   python bot.py
   ```

## Usage
- Send `/start` to the bot.
- Send any message containing a video link (e.g., YouTube, Vimeo, direct `.mp4` links).
- The bot will reply with the video URL.

## Notes
- This is a basic implementation.
- For streaming videos directly, additional setup is needed.