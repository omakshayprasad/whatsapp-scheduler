import subprocess
import datetime
import urllib.parse
import time

def get_today_apple_calendar_events():
    applescript = """
    on run
        set eventList to {}
        try
            tell application "Calendar"
                set theDate to current date
                set time of theDate to 0
                set nextDate to theDate + (1 * days)
                repeat with aCal in calendars
                    set myEvents to (every event of aCal whose start date >= theDate and start date < nextDate)
                    repeat with theEvent in myEvents
                        set eventName to summary of theEvent
                        set eventStart to start date of theEvent
                        set eventEnd to end date of theEvent
                        set end of eventList to eventName & "|||" & eventStart & "|||" & eventEnd
                    end repeat
                end repeat
            end tell
        on error errMsg
            return "ERROR: " & errMsg
        end try
        
        if (count of eventList) > 0 then
            local ASTID
            set ASTID to AppleScript's text item delimiters
            set AppleScript's text item delimiters to "###"
            set finalString to eventList as text
            set AppleScript's text item delimiters to ASTID
            return finalString
        else
            return ""
        end if
    end run
    """
    try:
        output = subprocess.run(['osascript', '-e', applescript], capture_output=True, text=True).stdout.strip()
        if not output or output.startswith("ERROR:"): return []
        events = []
        for event_raw in output.split("###"):
            if not event_raw.strip(): continue
            parts = event_raw.split("|||")
            if len(parts) >= 3:
                events.append({"title": parts[0].strip(), "start": parts[1].strip(), "end": parts[2].strip()})
        return events
    except:
        return []

from whatsapp_sender import send_whatsapp_message

def main():
    events = get_today_apple_calendar_events()
    today_str = datetime.datetime.now().strftime("%B %d, %Y")
    message = f"📅 *Meetings for {today_str}*\n\n"
    
    if not events:
        message += "No meetings scheduled for today."
    else:
        for e in events:
            st = e['start'].split("at")[-1].strip() if "at" in e['start'] else e['start']
            et = e['end'].split("at")[-1].strip() if "at" in e['end'] else e['end']
            message += f"⏱️ {st} - {et}: {e['title']}\n"
            
    message += "\n\n_Manual ONE-OFF execution from your AI Assistant._"
    
    print("Sending message based on TODAY's events...")
    print(message)
    send_whatsapp_message("+919483925482", message)
    print("Done!")

if __name__ == "__main__":
    main()
