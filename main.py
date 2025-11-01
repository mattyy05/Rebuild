from kivy.lang import Builder
from kivy.clock import Clock
from kivymd.app import MDApp
from kivy.utils import platform

# Only set window size for desktop, not mobile
if platform not in ('android', 'ios'):
    from kivy.core.window import Window
    Window.size = (1500, 800)


class RetailStoreApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Red"
        self.theme_cls.theme_style = "Light"
        return Builder.load_file("main.kv")
    
    def on_start(self):
        # Start session timer
        Clock.schedule_interval(self.update_session_timer, 1)
        self.session_seconds = 0
    
    def update_session_timer(self, dt):
        self.session_seconds += 1
        hours = self.session_seconds // 3600
        minutes = (self.session_seconds % 3600) // 60
        seconds = self.session_seconds % 60
        self.root.ids.session_time_label.text = f"Session: {hours:d}:{minutes:02d}:{seconds:02d}"
    
    def show_category(self, category_name):
        """Handle category selection"""
        print(f"Selected category: {category_name}")
    
    def navigate_to(self, screen_name):
        """Handle navigation button clicks"""
        print(f"Navigate to: {screen_name}")
    
    def checkout_with_selected_payment(self):
        """Handle checkout with selected payment method"""
        cash_selected = self.root.ids.cash_radio.active
        payment_method = "Cash" if cash_selected else "A/R"
        print(f"Checkout with payment method: {payment_method}")


if __name__ == "__main__":
    RetailStoreApp().run()
