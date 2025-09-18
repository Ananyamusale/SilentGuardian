import time
import os
from datetime import datetime
from plyer import sms, call

def log_message(message):
    # Use /sdcard for Android or local file for testing
    log_path = "/sdcard/listener_log.txt" if os.path.exists("/sdcard") else "listener_log.txt"
    with open(log_path, "a") as f:
        f.write(f"[{datetime.now()}] {message}\n")

def main():
    log_message("Listener service started.")

    start_time = time.time()
    emergency_triggered = False

    while True:
        # Log that we are listening
        log_message("Listening... no keyword yet.")

        # Simulate keyword detection after 15 seconds
        if not emergency_triggered and time.time() - start_time > 15:
            log_message("EMERGENCY KEYWORD DETECTED!")
            try:
                # Send SMS (replace with real number & message)
                sms.send(recipient="1234567890", message="This is a test emergency alert from Silent Guardian.")
                log_message("SMS sent to 1234567890.")

                # Make a call (replace with real number)
                call.makecall(tel="1234567890")
                log_message("Call initiated to 1234567890.")
            except Exception as e:
                log_message(f"Error during emergency actions: {e}")

            emergency_triggered = True

        time.sleep(5)  # Wait before next check

if __name__ == "__main__":
    main()

