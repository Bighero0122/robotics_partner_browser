from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Ellipse
from kivy.properties import NumericProperty
from kivy.metrics import dp
from .theme import Theme
import os

class RatingStars(BoxLayout):
    rating = NumericProperty(0)
    
    def __init__(self, rating=0, max_stars=5, show_number=True, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = dp(24)
        self.spacing = dp(3)
        self.rating = rating
        self.max_stars = max_stars
        self.show_number = show_number
        
        self.bind(rating=self.update_stars)
        self.update_stars()
    
    def hex_to_rgb(self, hex_color):
        try:
            hex_color = hex_color.lstrip('#')
            return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))
        except:
            return (1, 1, 1)
    
    def update_stars(self, *args):
        self.clear_widgets()
        
        rating_value = self.rating
        
        for i in range(self.max_stars):
            if i < int(rating_value):
                # Filled star
                star = StarIcon(filled=True)
            elif i < rating_value:
                # Half star
                star = StarIcon(filled=True, opacity=0.5)
            else:
                # Empty star
                star = StarIcon(filled=False)
            
            self.add_widget(star)
        
        if self.show_number:
            rating_text = Label(
                text=f' {rating_value:.1f}',
                color=self.hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
                font_size=dp(12),
                size_hint_x=None,
                width=dp(30),
                halign='left',
                valign='middle'
            )
            rating_text.bind(size=rating_text.setter('text_size'))
            self.add_widget(rating_text)


class StarIcon(Widget):
    def __init__(self, filled=True, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_x = None
        self.width = dp(18)
        self.height = dp(18)
        self.filled = filled
        
        self.bind(pos=self.draw_star, size=self.draw_star)
        self.draw_star()
    
    def hex_to_rgb(self, hex_color):
        try:
            hex_color = hex_color.lstrip('#')
            return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))
        except:
            return (1, 1, 1)
    
    def draw_star(self, *args):
        self.canvas.clear()
        
        with self.canvas:
            # Set color based on filled state
            if self.filled:
                Color(*self.hex_to_rgb(Theme.ACCENT), 1)
            else:
                Color(*self.hex_to_rgb(Theme.get_text_secondary_color()), 0.3)
            
            # Draw a simple filled circle as star (more reliable than complex star shape)
            center_x = self.x + self.width / 2
            center_y = self.y + self.height / 2
            radius = min(self.width, self.height) / 3
            
            if self.filled:
                # Filled circle
                Ellipse(pos=(center_x - radius, center_y - radius), 
                       size=(radius * 2, radius * 2))
            else:
                # Empty circle (outline only)
                Line(circle=(center_x, center_y, radius), width=1.5)


# Simple fallback version using basic shapes
class SimpleRatingStars(BoxLayout):
    def __init__(self, rating=0, show_number=True, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = dp(20)
        self.spacing = dp(2)
        
        full_stars = int(rating)
        
        for i in range(5):
            star = Widget()
            star.size_hint_x = None
            star.width = dp(12)
            star.height = dp(12)
            
            with star.canvas:
                if i < full_stars:
                    Color(*self.hex_to_rgb(Theme.ACCENT), 1)
                    Ellipse(pos=(0, 2), size=(dp(10), dp(10)))
                else:
                    Color(*self.hex_to_rgb(Theme.get_text_secondary_color()), 0.3)
                    Line(circle=(dp(5), dp(7), dp(5)), width=1)
            
            self.add_widget(star)
        
        if show_number:
            rating_text = Label(
                text=f' {rating:.1f}',
                color=self.hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
                font_size=dp(11),
                size_hint_x=None,
                width=dp(25),
                halign='left',
                valign='middle'
            )
            rating_text.bind(size=rating_text.setter('text_size'))
            self.add_widget(rating_text)
    
    def hex_to_rgb(self, hex_color):
        try:
            hex_color = hex_color.lstrip('#')
            return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))
        except:
            return (1, 1, 1)