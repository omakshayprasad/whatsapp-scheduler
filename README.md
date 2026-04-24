# WhatsApp Meeting Scheduler for Mac

A native, zero-configuration automation tool that reads your daily meetings from Microsoft Outlook and Apple Calendar and automatically sends you a summary on WhatsApp every evening at 9:00 PM.

## Features
- **Zero Configuration**: Simply run the installer and type in your phone number. No terminal knowledge required!
- **Works in the Background**: Native `launchd` integration ensures it runs at exactly 9:00 PM.
- **Sleep Resilient**: If your Mac is closed or asleep at 9:00 PM, the automation will intelligently pause and send your schedule the exact moment you open your MacBook.
- **Aggregates Calendars**: Pulls data seamlessly from both Apple Calendar and Microsoft Outlook using native AppleScripts.

## Installation for End Users
1. Download this entire folder to your Mac.
2. Double-click the **`Install_Scheduler.app`** icon.
3. When prompted, enter your phone number (e.g. `+1234567890`).
4. That's it! Your meetings will be sent to your WhatsApp every night.

## Developer Info
- Written in Python 3 using standard libraries.
- `main.py` is the entry point that aggregates the data and handles formatting.
- `whatsapp_sender.py` handles the UI scripting automation to send messages via WhatsApp Desktop.

## Requirements
- macOS 
- WhatsApp Desktop installed and logged in
- Microsoft Outlook and/or Apple Calendar configured on the Mac
