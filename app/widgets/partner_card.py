import os

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.behaviors import ButtonBehavior
from kivy.graphics import Color, RoundedRectangle
from kivy.properties import DictProperty, ObjectProperty
from kivy.metrics import dp

from .theme import Theme
from .rating_stars import RatingStars, SimpleRatingStars

class PartnerCard(ButtonBehavior, BoxLayout):
    partner_data = DictProperty({})
    on_card_press = ObjectProperty(None)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = dp(140)
        self.padding = [Theme.GAP_LARGE, Theme.GAP_MEDIUM]
        self.spacing = Theme.GAP_LARGE
        
        with self.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_surface_color()), 1)
            self.bg_rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[Theme.RADIUS]
            )
        
        self.bind(pos=self.update_graphics, size=self.update_graphics)
        self.bind(partner_data=self.update_content)
        self.bind(on_press=self.handle_press)
        
        self.setup_layout()
    
    def _hex_to_rgb(self, hex_color):
        """Convert hex color to RGB tuple"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))
    
    def setup_layout(self):
        # Robot image with better sizing
        self.robot_image = Image(
            size_hint_x=None,
            width=dp(100),
            allow_stretch=True,
            keep_ratio=True
        )
        self.add_widget(self.robot_image)
        
        # Content area with improved spacing
        content_layout = BoxLayout(
            orientation='vertical',
            spacing=Theme.GAP_SMALL
        )
        
        # Partner name with better typography
        self.name_label = Label(
            font_size=Theme.FONT_SIZE_LARGE,
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_y=None,
            height=dp(28),
            bold=True,
            halign='left',
            valign='middle'
        )
        self.name_label.bind(size=self.name_label.setter('text_size'))
        content_layout.add_widget(self.name_label)
        
        # Robot model
        self.robot_label = Label(
            font_size=Theme.FONT_SIZE_MEDIUM,
            color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
            size_hint_y=None,
            height=dp(24),
            halign='left',
            valign='middle'
        )
        self.robot_label.bind(size=self.robot_label.setter('text_size'))
        content_layout.add_widget(self.robot_label)
        
        # Rating and price row
        self.rating_price_layout = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(28),
            spacing=Theme.GAP_MEDIUM
        )
        
        content_layout.add_widget(self.rating_price_layout)
        
        # Tags with better styling
        self.tags_label = Label(
            font_size=Theme.FONT_SIZE_CAPTION,
            color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (0.8,),
            size_hint_y=None,
            height=dp(20),
            halign='left',
            valign='middle'
        )
        self.tags_label.bind(size=self.tags_label.setter('text_size'))
        content_layout.add_widget(self.tags_label)
        
        self.add_widget(content_layout)
    
    def update_graphics(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def update_content(self, instance, data):
        if not data:
            return
        
        
        image_paths = data.get('imgs', [])
        if image_paths and os.path.exists(image_paths[0]):
            self.robot_image.source = image_paths[0]
        else:
            self.robot_image.source = ''
        
        self.name_label.text = data.get('name', 'Unknown Partner')
        self.robot_label.text = data.get('robot', 'Unknown Robot')
        
        # Clear and rebuild rating/price layout
        self.rating_price_layout.clear_widgets()
        
        rating = data.get('reliability', 0)
        try:
            rating_widget = RatingStars(
                rating=rating,
                max_stars=5,
                show_number=True,
                size_hint_x=0.6
            )
        except Exception as e:
            rating_widget = SimpleRatingStars(
                rating=rating,
                show_number=True,
                size_hint_x=0.6
            )
        
        self.rating_price_layout.add_widget(rating_widget)
        
        price_label = Label(
            text=f"${data.get('hourly_usd', 0)}/hr",
            font_size=Theme.FONT_SIZE_MEDIUM,
            color=self._hex_to_rgb(Theme.ACCENT) + (1,),
            size_hint_x=0.4,
            bold=True,
            halign='right',
            valign='middle'
        )
        price_label.bind(size=price_label.setter('text_size'))
        self.rating_price_layout.add_widget(price_label)
        
        # Tags with improved display
        tags = data.get('tags', [])
        if tags:
            display_tags = tags[:3]  # Show max 3 tags
            tags_text = ' • '.join(display_tags)
            if len(tags) > 3:
                tags_text += f' +{len(tags) - 3}'
            self.tags_label.text = tags_text
        else:
            self.tags_label.text = 'No tags'
    
    def handle_press(self, *args):
        if self.on_card_press and self.partner_data:
            self.on_card_press(self.partner_data)
