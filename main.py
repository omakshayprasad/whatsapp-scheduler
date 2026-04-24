from outlook_extractor import get_tomorrow_outlook_events
from apple_calendar_extractor import get_tomorrow_apple_calendar_events
from whatsapp_sender import send_whatsapp_message
import datetime

# =====================================================================
# CONFIGURATION
# =====================================================================
# Enter the target phone number here (include country code, e.g., "+1234567890")
TARGET_PHONE_NUMBER = "+919483925482"

# Set this to True to automatically simulate pressing 'Enter' after 
# WhatsApp opens. Set to False if you want to click send manually or 
# if you get permissions errors.
AUTO_SEND = True
# =====================================================================


def format_meeting_list(events):
    """
    Takes a list of event dictionaries and formats them into a neat string.
    """
    if not events:
        return "No meetings scheduled for tomorrow."
        
    lines = []
    
    # Optional: You could sort events by time here by parsing the start string
    # For now, we list them as they come from the extractors
    
    for event in events:
        title = event.get('title', 'Unknown Meeting')
        
        # Depending on AppleScript return format, the date/time string might need cleaning
        # Mostly AppleScript returns "Day, Date at Time". We'll just use what it gives us.
        start = event.get('start', 'Unknown Start')
        end = event.get('end', 'Unknown End')
        source = event.get('source', '')
        
        # Simple extraction of just the time part if the format is "Date at Time"
        if "at" in start:
            start_time = start.split("at")[-1].strip()
        else:
            start_time = start
            
        if "at" in end:
            end_time = end.split("at")[-1].strip()
        else:
            end_time = end
            
        source_label = f" [{source}]" if source else ""
            
        lines.append(f"⏱️ {start_time} - {end_time}: {title}{source_label}")
        
    return "\n".join(lines)


def main():
    print("🗓️ Starting Calendar Extractor...")
    tomorrow = datetime.datetime.now() + datetime.timedelta(days=1)
    tomorrow_str = tomorrow.strftime("%B %d, %Y")
    
    print("-> Fetching from Microsoft Outlook...")
    outlook_events = get_tomorrow_outlook_events()
    print(f"   Found {len(outlook_events)} events.")
    
    print("-> Fetching from Apple Calendar...")
    apple_events = get_tomorrow_apple_calendar_events()
    print(f"   Found {len(apple_events)} events.")
    
    # Combine both lists
    all_events = outlook_events + apple_events
    
    # Format the message
    message_header = f"📅 *Meetings for {tomorrow_str}*\n\n"
    message_body = format_meeting_list(all_events)
    message_footer = "\n\n_Automated message from your Mac._"
    
    full_message = message_header + message_body + message_footer
    
    print("\n--- Message Preview ---")
    print(full_message)
    print("-----------------------\n")
    
    if not TARGET_PHONE_NUMBER:
        print("⚠️ TARGET_PHONE_NUMBER is not set in main.py!")
        print("Please edit main.py and set the target phone number, then run again.")
        return
        
    print(f"Sending via WhatsApp to {TARGET_PHONE_NUMBER}...")
    success = send_whatsapp_message(TARGET_PHONE_NUMBER, full_message, auto_send=AUTO_SEND)
    
    if success:
        print("✅ Automation trigger successful!")
    else:
        print("❌ Automation failed.")

if __name__ == "__main__":
    main()
