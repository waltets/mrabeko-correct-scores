from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
import webbrowser
Window.clearcolor=(0,0.08,0,1)
AIRTEL="0752077397"
CODE="ABEKO2026"
class Main(BoxLayout):
 def __init__(self,**kw):
  super().__init__(orientation="vertical",padding=20,spacing=12,**kw)
  self.title=Label(text="MR ABEKO\nCORRECT SCORES",font_size=32,bold=True,color=(0,1,0.3,1))
  self.body=Label(text="TODAY FREE\n\nArsenal vs Chelsea\nCorrect Score: 2-1\n\nReal Madrid vs Barca\nCorrect Score: 1-1",font_size=22)
  self.add_widget(self.title);self.add_widget(self.body)
  self.code=TextInput(hint_text="Enter VIP unlock code",multiline=False,size_hint_y=None,height=55)
  self.add_widget(self.code)
  for t,f in [("TODAY FREE",self.free),("VIP - 5K AIRTEL",self.vip),("UNLOCK VIP",self.unlock),("I HAVE PAID - WHATSAPP",self.wa)]:
   b=Button(text=t,font_size=20,background_color=(0,0.6,0,1));b.bind(on_press=lambda x,f=f:f());self.add_widget(b)
 def free(self):self.body.text="TODAY FREE\n\nArsenal vs Chelsea\nCorrect Score: 2-1\n\nReal Madrid vs Barca\nCorrect Score: 1-1"
 def vip(self):self.body.text=f"VIP CORRECT SCORES\n\nSend UGX 5,000 Airtel\nNumber: {AIRTEL}\nName: Abeko Yunusu\n\nThen tap I HAVE PAID"
 def unlock(self):
  self.body.text="VIP UNLOCKED\n\nMan City vs Liverpool\nCorrect Score: 3-1\n\nBayern vs Dortmund\nCorrect Score: 2-0" if self.code.text.strip()==CODE else "Wrong code bro.\nPay 5k Airtel first."
 def wa(self):webbrowser.open("https://wa.me/256"+AIRTEL[1:]+"?text=I%20have%20paid%205k%20for%20VIP")
class AbekoApp(App):
 def build(self):return Main()
AbekoApp().run()
