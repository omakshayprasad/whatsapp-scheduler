import subprocess
import datetime

def get_tomorrow_apple_calendar_events():
    """
    Extracts tomorrow's calendar events from Apple Calendar using AppleScript.
    Returns a list of dictionaries with title, start, and end times.
    """
    applescript = """
    on run
        set eventList to {}
        try
            tell application "Calendar"
                set theDate to (current date) + (1 * days)
                set time of theDate to 0 -- midnight tomorrow
                set nextDate to theDate + (1 * days)
                
                -- Loop through all calendars
                repeat with aCal in calendars
                    -- Get events for tomorrow in this calendar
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
        
        -- Join list with a specific delimiter to parse in Python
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
        result = subprocess.run(['osascript', '-e', applescript], capture_output=True, text=True)
        
        output = result.stdout.strip()
        
        if not output:
            return []
            
        if output.startswith("ERROR:"):
            print(f"Failed to fetch Apple Calendar events: {output}")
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
                    "source": "Apple Calendar"
                })
                
        return events
        
    except Exception as e:
        print(f"Error executing AppleScript for Apple Calendar: {e}")
        return []

if __name__ == "__main__":
    events = get_tomorrow_apple_calendar_events()
    for e in events:
        print(f"Apple Calendar Event: {e['title']} ({e['start']} - {e['end']})")
