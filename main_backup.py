from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.clock import Clock
import threading
import time

EMERGENCY_KEYWORD = "blue mango"

# Simulated emergency action
def trigger_emergency():
    print("[⚠] Emergency Triggered!")  # Only print
    # DO NOT use plyer or file writing here

# Fake listener
def fake_listen_for_keyword():
    print("[🎙️] Simulating listening...")
    time.sleep(3)
    trigger_emergency()

# UI
class MainScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.label = Label(text="Silent Guardian Ready", font_size=22)
        self.add_widget(self.label)
        self.btn = Button(text="Start Listening", font_size=20)
        self.btn.bind(on_press=self.start_listening)
        self.add_widget(self.btn)

    def update_label(self, *args):
        self.label.text = f"Listening for: '{EMERGENCY_KEYWORD}'"

    def start_listening(self, instance):
        threading.Thread(target=fake_listen_for_keyword, daemon=True).start()
        Clock.schedule_once(self.update_label)

class SilentGuardianApp(App):
    def build(self):
        return MainScreen()

if __name__ == '__main__':
    SilentGuardianApp().run()
