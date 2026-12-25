from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle

Window.clearcolor = (0.035, 0.035, 0.045, 1)

GOLD = (0.95, 0.70, 0.20, 1)
WHITE = (1, 1, 1, 1)
DARK = (0.07, 0.07, 0.08, 1)

class Main(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        header = BoxLayout(size_hint_y=None, height=100,
                           padding=10)

        title = Label(
            text="[b]WALTERS[/b]\n[color=EFB333]CORRECT SCORES[/color]",
            markup=True,
            font_size=27,
            halign="center"
        )

        header.add_widget(title)
        self.add_widget(header)

        self.body = Label(
            text="[b]WELCOME TO WALTERS[/b]\n\n"
                 "Your football analysis centre.\n\n"
                 "Accurate statistics. Smart predictions.\n\n"
                 "[color=EFB333]FOOTBALL INTELLIGENCE[/color]",
            markup=True,
            font_size=19,
            halign="center",
            valign="middle"
        )

        scroll = ScrollView()
        scroll.add_widget(self.body)
        self.add_widget(scroll)

        nav = BoxLayout(size_hint_y=None, height=65, spacing=3)

        for t in ["HOME", "FIXTURES", "AI TIPS", "MANUAL", "HISTORY"]:
            b = Button(
                text=t,
                background_normal="",
                background_color=(0.13, 0.11, 0.07, 1),
                color=GOLD,
                bold=True,
                font_size=11
            )
            b.bind(on_press=lambda x, t=t: self.show(t))
            nav.add_widget(b)

        self.add_widget(nav)

    def show(self, t):
        pages = {
            "HOME": "[b]WALTERS CORRECT SCORES[/b]\n\nWelcome!\n\nFootball analysis centre.",
            "FIXTURES": "[b]UPCOMING FIXTURES[/b]\n\nMatch fixtures will appear here.",
            "AI TIPS": "[b]AI PREDICTIONS[/b]\n\nStatistical prediction engine coming soon.",
            "MANUAL": "[b]MANUAL PREDICTIONS[/b]\n\nYour own predictions will appear here.",
            "HISTORY": "[b]PREDICTION HISTORY[/b]\n\nYour previous predictions and results."
        }

        self.body.text = pages.get(t, t)
        
class WaltersApp(App):
    def build(self):
        self.title = "WALTERS CORRECT SCORES"
        return Main()

WaltersApp().run()
