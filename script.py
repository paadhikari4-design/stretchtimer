import time
import sys
import os

def start_stretch_timer():
    # 30 minutes in seconds
    interval = 30 * 60 
    
    print("Stretch Timer started! I will remind you every 30 minutes.")
    print("Press Ctrl+C in this terminal to stop the script.")

    while True:
        # Wait for the specified interval
        time.sleep(interval)
        
        # Trigger the system notification
        try:
            from plyer import notification
            notification.notify(
                title="Stretch Break!",
                message="You've been sitting for 30 minutes. Stand up and move!",
                app_name="HealthTimer",
                timeout=10 # Notification stays for 10 seconds
            )
        except Exception as e:
            if sys.platform == 'darwin':
                os.system("osascript -e 'display notification \"Time to stand up and move!\" with title \"Stretch Break!\"'")
            else:
                print("Stretch Break! You've been sitting for 30 minutes. Stand up and move!")

if __name__ == "__main__":
    try:
        start_stretch_timer()
    except KeyboardInterrupt:
        print("\nTimer stopped. Stay healthy!")
