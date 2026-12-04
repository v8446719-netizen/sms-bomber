from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.switch import Switch
from kivy.uix.popup import Popup
from kivy.uix.gridlayout import GridLayout
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from core import BomberEngine
import threading

Window.clearcolor = get_color_from_hex('#1a1a24')

class MainLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=10, **kwargs)
        self.add_widget(Label(text="Bomber", font_size=40, bold=True, size_hint_y=None, height=60, color=get_color_from_hex('#ffffff')))
        
        input_box = BoxLayout(orientation='horizontal', size_hint_y=None, height=60, spacing=10)
        self.phone_input = TextInput(text="+7 953 528 17 04", multiline=False, font_size=20, background_color=get_color_from_hex('#2a2a35'), foreground_color=(1,1,1,1))
        input_box.add_widget(self.phone_input)
        
        self.start_btn = Button(text="Начать", font_size=20, background_color=get_color_from_hex('#a1b4ff'), background_normal='')
        self.start_btn.bind(on_press=self.start_attack)
        input_box.add_widget(self.start_btn)
        self.add_widget(input_box)
        
        self.add_widget(Label(text="Недавние атаки", size_hint_y=None, height=30, color=get_color_from_hex('#888888')))
        self.log_label = Label(text="Готов к работе", color=get_color_from_hex('#aaaaaa'))
        self.add_widget(self.log_label)
        
        self.settings_btn = Button(text="Настройки", size_hint_y=None, height=50, background_color=get_color_from_hex('#444455'))
        self.settings_btn.bind(on_press=self.open_settings)
        self.add_widget(self.settings_btn)

    def start_attack(self, instance):
        phone = self.phone_input.text.strip()
        if len(phone) < 10:
            self.log_label.text = "Ошибка: неверный номер"
            return
        self.log_label.text = f"Атака на {phone}..."
        self.start_btn.disabled = True
        threading.Thread(target=self.run_engine, args=(phone,), daemon=True).start()

    def run_engine(self, phone):
        engine = BomberEngine()
        engine.run(phone)
        Clock.schedule_once(lambda dt: self.finish_attack(), 1)

    def finish_attack(self):
        self.log_label.text = "Атака завершена."
        self.start_btn.disabled = False

    def open_settings(self, instance):
        content = BoxLayout(orientation='vertical', spacing=10, padding=10)
        content.add_widget(Label(text="Регулировка скорости атаки", color=(1,1,1,1)))
        grid = GridLayout(cols=2, spacing=10)
        grid.add_widget(Label(text="Обратные звонки"))
        grid.add_widget(Switch(active=False))
        grid.add_widget(Label(text="Telegram авторизация"))
        grid.add_widget(Switch(active=False))
        grid.add_widget(Label(text="Атака с браузера"))
        grid.add_widget(Switch(active=True))
        content.add_widget(grid)
        btn = Button(text="Применить", size_hint_y=None, height=50, background_color=get_color_from_hex('#a1b4ff'))
        content.add_widget(btn)
        popup = Popup(title="Настройки", content=content, size_hint=(0.9, 0.6), background_color=get_color_from_hex('#1a1a24'))
        btn.bind(on_press=popup.dismiss)
        popup.open()

class BomberApp(App):
    def build(self):
        self.title = "Bomber"
        return MainLayout()

if __name__ == "__main__":
    BomberApp().run()
