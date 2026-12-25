from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

Window.clearcolor = (0.025, 0.04, 0.035, 1)

GREEN = (0.0, 0.75, 0.35, 1)
WHITE = (1, 1, 1, 1)

class Dashboard(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(
            orientation="vertical",
            padding=18,
            spacing=15,
            **kwargs
        )

        self.add_widget(Label(
            text="MR ABEKO",
            font_size=34,
            bold=True,
            color=GREEN,
            size_hint_y=None,
            height=65
        ))

        self.add_widget(Label(
            text="CORRECT SCORES",
            font_size=18,
            color=WHITE,
            size_hint_y=None,
            height=35
        ))

        self.content = Label(
            text="FOOTBALL INTELLIGENCE\n\nWelcome to MR ABEKO.\n\nYour football analysis platform.",
            font_size=19,
            color=WHITE,
            halign="center"
        )
        self.add_widget(self.content)

        for name in ["HOME", "FIXTURES", "STATISTICS", "ABOUT"]:
            button = Button(
                text=name,
                font_size=17,
                bold=True,
                background_normal="",
                background_color=GREEN,
                size_hint_y=None,
                height=55
            )
            button.bind(
                on_press=lambda instance, page=name:
                self.navigate(page)
            )
            self.add_widget(button)

    def navigate(self, page):
        self.content.text = (
            f"{page}\n\n"
            "MR ABEKO football intelligence.\n\n"
            "This section is under development."
        )

class MrAbeko(App):
    def build(self):
        self.title = "MR ABEKO CORRECT SCORES"
        return Dashboard()

MrAbeko().run()
