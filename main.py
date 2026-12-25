from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
import webbrowser
Window.clearcolor=(0.02,0.12,0.05,1)
class Main(BoxLayout):
 def __init__(self,**kw):
  super().__init__(orientation='vertical',padding=15,spacing=10,**kw)
  self.add_widget(Label(text='MR ABEKO\nCORRECT SCORES',font_size=28,bold=True,color=(1,0.78,0.1,1),size_hint_y=None,height=80))
  self.body=Label(text='2026-12-25\n\nPremier League 18:00\nArsenal vs Chelsea\nPick: 2-1   Odds: 8.50\n\nLa Liga 21:00\nReal Madrid vs Barcelona\nPick: 1-1   Odds: 6.20\n\nTotal Odds: 52.70',font_size=20)
  self.add_widget(self.body)
  nav=BoxLayout(size_hint_y=None,height=60,spacing=5)
  for t in ['FREE','VIP','PREMIUM','HISTORY']:
   b=Button(text=t,background_color=(0,0.4,0.15,1),bold=True)
   b.bind(on_press=lambda x,t=t:self.show(t))
   nav.add_widget(b)
  self.add_widget(nav)
 def show(self,t):
  self.body.text='FREE TIPS\n\nArsenal vs Chelsea\nPick: 2-1 Odds: 8.50' if t=='FREE' else t+'\n\nSend 5,000 Airtel\nWhatsApp me after paying'
class AbekoApp(App):
 def build(self):
  return Main()
AbekoApp().run()
