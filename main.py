from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.modalview import ModalView
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
import threading
import time
from datetime import datetime

# Emergency keyword
EMERGENCY_KEYWORD = "blue mango"

# Load beep sound (optional)
beep = SoundLoader.load("beep.wav")  # Place a small beep.wav in your folder

# Emergency pop-up with flashing effect
def show_emergency_popup():
    popup = ModalView(size_hint=(1, 1))
    label = Label(
        text=f"[b][color=ffffff]⚠ EMERGENCY: '{EMERGENCY_KEYWORD.upper()}' DETECTED! ⚠[/color][/b]",
        markup=True,
        font_size=30
    )
    popup.add_widget(label)

    colors = [(1, 0, 0, 1), (0.6, 0, 0, 1)]  # red, dark red
    def flash(index=0, count=0):
        popup.background_color = colors[index % 2]
        if count < 10:
            Clock.schedule_once(lambda dt: flash(index + 1, count + 1), 0.5)
        else:
            popup.dismiss()
    flash()
    popup.open()
    return popup

# Fake listener
def fake_listen_for_keyword(log_layout, start_btn):
    print("[INFO] Simulating listening...")
    time.sleep(3)
    Clock.schedule_once(lambda dt: trigger_emergency(log_layout, start_btn))

# Trigger emergency safely in main thread
def trigger_emergency(log_layout, start_btn, dt=0):
    timestamp = datetime.now().strftime("%H:%M:%S")
    emergency_label = Label(
        text=f"[color=ff0000][b]{timestamp} ⚠ EMERGENCY: '{EMERGENCY_KEYWORD.upper()}' DETECTED! ⚠[/b][/color]",
        markup=True,
        size_hint_y=None,
        height=40
    )
    log_layout.add_widget(emergency_label)
    Clock.schedule_once(lambda dt: log_layout.parent.scroll_to(emergency_label))
    start_btn.disabled = True
    print(f"[ALERT] Emergency Triggered! Keyword: {EMERGENCY_KEYWORD}")
    
    # Play beep sound
    if beep:
        beep.play()
    
    show_emergency_popup()

# Main UI
class MainScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = 20
        self.spacing = 10

        # Status label
        self.status_label = Label(
            text="[color=00ff00]Silent Guardian Ready ✅[/color]",
            font_size=22,
            markup=True,
            size_hint_y=None,
            height=40
        )
        self.add_widget(self.status_label)

        # Scrollable log
        self.scroll_view = ScrollView(size_hint=(1, 1))
        self.log_layout = GridLayout(cols=1, spacing=5, size_hint_y=None)
        self.log_layout.bind(minimum_height=self.log_layout.setter('height'))
        self.scroll_view.add_widget(self.log_layout)
        self.add_widget(self.scroll_view)

        # Buttons container
        btn_container = BoxLayout(size_hint_y=None, height=50, spacing=10)

        # Start button
        self.start_btn = Button(text="Start Listening 🎙️", font_size=20)
        self.start_btn.bind(on_press=self.start_listening)
        btn_container.add_widget(self.start_btn)

        # Reset button
        self.reset_btn = Button(text="Reset Log 🔄", font_size=20)
        self.reset_btn.bind(on_press=self.reset_log)
        btn_container.add_widget(self.reset_btn)

        self.add_widget(btn_container)

    def update_status(self, *args):
        self.status_label.text = f"[color=ffff00]Listening for: '{EMERGENCY_KEYWORD}' 🎧[/color]"

    def start_listening(self, instance):
        Clock.schedule_once(self.update_status)
        threading.Thread(target=fake_listen_for_keyword, args=(self.log_layout, self.start_btn), daemon=True).start()

    def reset_log(self, instance):
        self.log_layout.clear_widgets()
        self.status_label.text = "[color=00ff00]Silent Guardian Ready ✅[/color]"
        self.start_btn.disabled = False

# App class
class SilentGuardianApp(App):
    def build(self):
        return MainScreen()

if __name__ == "__main__":
    SilentGuardianApp().run()
