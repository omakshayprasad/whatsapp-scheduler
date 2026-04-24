import urllib.parse
import subprocess
import time

def is_screen_unlocked():
    """
    Checks if the macOS screen is currently unlocked and active by asking System Events
    for the frontmost application. If the screen is locked, this usually returns
    'loginwindow', 'ScreenSaverEngine', or throws an error.
    """
    try:
        applescript = 'tell application "System Events" to get name of first application process whose frontmost is true'
        result = subprocess.run(['osascript', '-e', applescript], capture_output=True, text=True)
        out = result.stdout.strip()
        
        # If it failed to get a process or the process is the lock screen/screensaver
        if result.returncode != 0 or not out or "loginwindow" in out or "ScreenSaverEngine" in out:
            return False
            
        return True
    except:
        return False

def wait_for_unlock():
    """
    Pauses execution until the screen is unlocked.
    """
    if is_screen_unlocked():
        return
        
    print("Screen appears to be locked or asleep. Waiting for you to unlock the Mac before sending WhatsApp message...")
    while not is_screen_unlocked():
        time.sleep(2)
    print("Mac unlocked! Proceeding...")

def send_whatsapp_message(phone_number, message, auto_send=True):
    """
    Opens the WhatsApp Desktop app (or WhatsApp Web if default handler) with the pre-filled message.
    
    Args:
        phone_number (str): The phone number including country code (e.g., +1234567890).
        message (str): The text message to send.
        auto_send (bool): If True, attempts to simulate the Enter key to send automatically.
    """
    if not phone_number:
        print("Error: No phone number provided for WhatsApp.")
        return False
        
    print(f"Preparing to send a message to {phone_number}...")
    
    # Strip any spaces, dashes, or pluses from the phone number format for the URL
    clean_phone = ''.join(c for c in phone_number if c.isdigit())
    
    # URL encode the message
    encoded_message = urllib.parse.quote(message)
    
    # Create the whatsapp URL scheme
    url = f"whatsapp://send?phone={clean_phone}&text={encoded_message}"
    
    try:
        # Open the URL using macOS 'open' command
        subprocess.run(['open', url])
        
        # If auto_send is enabled, wait for the app to load and simulate pressing Enter
        if auto_send:
            # Crucial step: wait for the screen to be unlocked so the keystroke doesn't get blocked by macOS security
            wait_for_unlock()
            
            print("Waiting for WhatsApp to load before sending (5 seconds)...")
            time.sleep(5) # Adjust this delay if your Mac is slower or faster
            
            applescript = """
            tell application "WhatsApp" to activate
            delay 1
            tell application "System Events"
                tell process "WhatsApp"
                    keystroke return
                end tell
            end tell
            """
            subprocess.run(['osascript', '-e', applescript])
            print("Message requested to be sent.")
            
        return True
    except Exception as e:
        print(f"Failed to open WhatsApp: {e}")
        return False

if __name__ == "__main__":
    # Test execution
    # Set auto_send to False to just open the window with the text
    send_whatsapp_message("1234567890", "Test message from AppleScript/Python orchestration.", auto_send=False)
