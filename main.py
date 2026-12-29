from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window

Window.clearcolor = (0.025, 0.025, 0.035, 1)

GOLD = (0.95, 0.70, 0.20, 1)
WHITE = (1, 1, 1, 1)

class Main(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        header = BoxLayout(size_hint_y=None, height=95, padding=10)
        header.add_widget(Label(
            text="[b]ABEKO[/b]\n[color=EFB333]SPORTS ANALYTICS[/color]",
            markup=True, font_size=25
        ))
        self.add_widget(header)

        self.scroll = ScrollView()
        self.body = Label(
            markup=True,
            halign="center",
            valign="top",
            size_hint_y=None,
            padding=20,
            font_size=17
        )
        self.body.bind(texture_size=self.body.setter("size"))
        self.scroll.add_widget(self.body)
        self.add_widget(self.scroll)

        nav = BoxLayout(size_hint_y=None, height=65, spacing=2)

        for page in ["HOME", "FIXTURES", "ANALYSIS", "STATS", "HISTORY"]:
            btn = Button(
                text=page,
                font_size=10,
                bold=True,
                color=GOLD,
                background_normal="",
                background_color=(0.12, 0.10, 0.07, 1)
            )
            btn.bind(on_press=lambda x, p=page: self.show(p))
            nav.add_widget(btn)

        self.add_widget(nav)
        self.show("HOME")

    def show(self, page):
        pages = {
            "HOME": "[b][color=EFB333]WELCOME TO ABEKO[/color][/b]\n\nFOOTBALL INTELLIGENCE\n\nYour football analytics centre.\n\n[color=EFB333]MATCH STATISTICS[/color]\n\nTeam performance\n\nMatch analysis\n\nFootball data\n\nProfessional statistical reports",
            "FIXTURES": "[b][color=EFB333]UPCOMING FIXTURES[/color][/b]\n\nFootball fixtures will appear here.\n\nMatch schedules and team information.",
            "ANALYSIS": "[b][color=EFB333]MATCH ANALYSIS[/color][/b]\n\nDetailed team comparisons.\n\nRecent form\n\nHead-to-head statistics\n\nHome and away performance.",
            "STATS": "[b][color=EFB333]TEAM STATISTICS[/color][/b]\n\nGoals scored\n\nGoals conceded\n\nClean sheets\n\nRecent performance.",
            "HISTORY": "[b][color=EFB333]ANALYSIS HISTORY[/color][/b]\n\nPrevious statistical reports and their recorded results."
        }
        self.body.text = pages[page]

class AbekoApp(App):
    def build(self):
        self.title = "ABEKO SPORTS ANALYTICS"
        return Main()

AbekoApp().run()
