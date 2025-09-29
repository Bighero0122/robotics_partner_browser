from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle
from kivy.properties import ListProperty
from kivy.metrics import dp
from .theme import Theme

class TagChip(Button):
    def __init__(self, tag_text, is_selected=False, **kwargs):
        super().__init__(**kwargs)
        self.text = tag_text
        self.size_hint = (None, None)
        self.height = dp(36)
        self.width = len(tag_text) * dp(9) + dp(24)
        self.font_size = Theme.FONT_SIZE_SMALL
        self.is_selected = is_selected
        self.background_normal = ''
        
        with self.canvas.before:
            self.bg_color = Color()
            self.bg_rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(18)]
            )
        
        self.bind(pos=self.update_graphics, size=self.update_graphics)
        self.update_appearance()
    
    def hex_to_rgb(self, hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))
    
    def update_graphics(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def update_appearance(self):
        if self.is_selected:
            self.bg_color.rgba = self.hex_to_rgb(Theme.ACCENT) + (1,)
            self.color = self.hex_to_rgb('#FFFFFF') + (1,)
        else:
            self.bg_color.rgba = self.hex_to_rgb(Theme.get_surface_variant_color()) + (1,)
            self.color = self.hex_to_rgb(Theme.get_text_primary_color()) + (1,)
    
    def toggle_selection(self):
        self.is_selected = not self.is_selected
        self.update_appearance()

class TagChips(ScrollView):
    tags = ListProperty([])
    selected_tags = ListProperty([])
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.do_scroll_y = False
        self.size_hint_y = None
        self.height = dp(48)
        
        self.background_color = (0, 0, 0, 0)  # Transparent background
        self.background_normal = ''
        
        self.container = BoxLayout(
            orientation='horizontal',
            size_hint_x=None,
            spacing=Theme.GAP_SMALL,
            padding=[0, dp(6)]
        )
        self.container.bind(minimum_width=self.container.setter('width'))
        self.add_widget(self.container)
        
        self.bind(tags=self.update_chips)
        self.on_selection_change = []
    
    def update_chips(self, instance, tags):
        self.container.clear_widgets()
        
        # Only create chips if there are tags
        if not tags:
            return
        
        for tag in tags:
            chip = TagChip(
                tag,
                is_selected=tag in self.selected_tags
            )
            chip.bind(on_press=lambda x, t=tag: self.toggle_tag(t))
            self.container.add_widget(chip)
    
    def update_theme(self):
        """Update theme for all tag chips"""
        for chip in self.container.children:
            if hasattr(chip, 'update_appearance'):
                chip.update_appearance()
    
    def toggle_tag(self, tag):
        if tag in self.selected_tags:
            self.selected_tags.remove(tag)
        else:
            self.selected_tags.append(tag)
        
        for chip in self.container.children:
            if hasattr(chip, 'text') and chip.text == tag:
                chip.toggle_selection()
        
        # Trigger callbacks
        for callback in self.on_selection_change:
            callback(self.selected_tags)