from kivy.uix.label import Label
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from .theme import Theme

class Toast(Label):
    def __init__(self, message, duration=3.0, **kwargs):
        super().__init__(**kwargs)
        self.text = message
        self.font_size = dp(14)
        self.color = self.hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        self.size_hint = (None, None)
        self.height = dp(56)
        self.width = max(dp(280), len(message) * dp(7) + dp(40))
        self.halign = 'center'
        self.valign = 'middle'
        self.text_size = (self.width - dp(20), None)
        
        with self.canvas.before:
            Color(*self.hex_to_rgb(Theme.get_surface_color()), 0.95)
            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[Theme.RADIUS]
            )
        
        self.bind(pos=self.update_rect, size=self.update_rect)
        self.duration = duration
    
    def hex_to_rgb(self, hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))
    
    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size
    
    def show(self, parent):
        self.center_x = parent.center_x
        self.y = dp(120)
        self.opacity = 0
        
        parent.add_widget(self)
        
        # Animate in with bounce effect
        anim_in = Animation(opacity=1, y=dp(140), duration=0.4, t='out_back')
        anim_in.start(self)
        
        # Schedule removal
        Clock.schedule_once(lambda dt: self.hide(parent), self.duration)
    
    def hide(self, parent):
        anim_out = Animation(opacity=0, y=dp(100), duration=0.3, t='in_quart')
        anim_out.bind(on_complete=lambda *args: parent.remove_widget(self))
        anim_out.start(self)

def show_toast(parent, message, duration=3.0):
    toast = Toast(message, duration)
    toast.show(parent)
    return toast
