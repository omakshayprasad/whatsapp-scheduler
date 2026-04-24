import subprocess
import datetime
import re

def get_tomorrow_outlook_events():
    """
    Extracts tomorrow's calendar events from Microsoft Outlook using AppleScript.
    Returns a list of dictionaries with title, start, and end times.
    """
    applescript = """
    on run
        set eventList to {}
        try
            tell application "Microsoft Outlook"
                set theDate to (current date) + (1 * days)
                set time of theDate to 0 -- midnight tomorrow
                set nextDate to theDate + (1 * days)
                
                -- Get events for tomorrow
                set myEvents to calendar events whose start time >= theDate and start time < nextDate
                
                repeat with theEvent in myEvents
                    set eventName to subject of theEvent
                    set eventStart to start time of theEvent
                    set eventEnd to end time of theEvent
                    set end of eventList to eventName & "|||" & eventStart & "|||" & eventEnd
                end repeat
            end tell
        on error errMsg
            return "ERROR: " & errMsg
        end try
        
        -- Join list with a specific delimiter to parse in Python
        local ASTID
        set ASTID to AppleScript's text item delimiters
        set AppleScript's text item delimiters to "###"
        set finalString to eventList as text
        set AppleScript's text item delimiters to ASTID
        return finalString
    end run
    """
    
    try:
        result = subprocess.run(['osascript', '-e', applescript], capture_output=True, text=True)
        
        output = result.stdout.strip()
        
        if not output:
            return []
            
        if output.startswith("ERROR:"):
            print(f"Failed to fetch Outlook events: {output}")
            return []
            
        events_raw = output.split("###")
        events = []
        
        for event_raw in events_raw:
            if not event_raw.strip():
                continue
                
            parts = event_raw.split("|||")
            if len(parts) >= 3:
                events.append({
                    "title": parts[0].strip(),
                    "start": parts[1].strip(),
                    "end": parts[2].strip(),
                    "source": "Outlook"
                })
                
        return events
        
    except Exception as e:
        print(f"Error executing AppleScript for Outlook: {e}")
        return []

if __name__ == "__main__":
    events = get_tomorrow_outlook_events()
    for e in events:
        print(f"Outlook Event: {e['title']} ({e['start']} - {e['end']})")
