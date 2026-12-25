from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.025, 0.045, 0.04, 1)

GREEN = (0.0, 0.65, 0.30, 1)
DARK = (0.04, 0.09, 0.07, 1)
WHITE = (1, 1, 1, 1)

class Main(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical",
                         padding=15, spacing=12, **kwargs)

        header = BoxLayout(size_hint_y=None, height=75)
        self.logo = Label(
            text="MR ABEKO",
            font_size=29,
            bold=True,
            color=GREEN
        )
        header.add_widget(self.logo)
        self.add_widget(header)

        self.subtitle = Label(
            text="FOOTBALL INTELLIGENCE",
            font_size=13,
            color=WHITE,
            size_hint_y=None,
            height=30
        )
        self.add_widget(self.subtitle)

        self.body = BoxLayout(orientation="vertical", spacing=12)
        self.add_widget(self.body)

        nav = GridLayout(cols=3, spacing=6,
                         size_hint_y=None, height=55)

        for name, page in [
            ("HOME", self.home),
            ("FIXTURES", self.fixtures),
            ("STATISTICS", self.statistics)
        ]:
            btn = Button(
                text=name,
                background_normal="",
                background_color=GREEN,
                color=WHITE,
                bold=True
            )
            btn.bind(on_press=lambda x, p=page: p())
            nav.add_widget(btn)

        self.add_widget(nav)
        self.home()

    def show(self, title, content):
        self.body.clear_widgets()

        self.body.add_widget(Label(
            text=title,
            font_size=23,
            bold=True,
            color=GREEN,
            size_hint_y=None,
            height=55
        ))

        self.body.add_widget(Label(
            text=content,
            font_size=17,
            color=WHITE,
            halign="left",
            valign="top"
        ))

    def home(self):
        self.show(
            "WELCOME",
            "Your football analysis centre.\n\n"
            "Explore:\n\n"
            "• Upcoming fixtures\n\n"
            "• Team performance\n\n"
            "• Historical results\n\n"
            "• Head-to-head records\n\n"
            "• League statistics\n\n"
            "Data-driven football intelligence.\n\n"
            "Version 1.0"
        )

    def fixtures(self):
        self.show(
            "FIXTURES",
            "UPCOMING MATCHES\n\n"
            "Match information will appear here "
            "when connected to a football data provider.\n\n"
            "No live data connected yet."
        )

    def statistics(self):
        self.show(
            "STATISTICS",
            "FOOTBALL DATA CENTRE\n\n"
            "Team form\n\n"
            "Historical results\n\n"
            "Goals statistics\n\n"
            "Head-to-head records\n\n"
            "League performance\n\n"
            "Statistical data integration: PENDING"
        )

class AbekoApp(App):
    def build(self):
        self.title = "MR ABEKO CORRECT SCORES"
        return Main()

AbekoApp().run()
