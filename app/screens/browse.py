import os
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp

from ..widgets.theme import Theme
from ..widgets.partner_card import PartnerCard
from ..widgets.tag_chips import TagChips


class BrowseScreen(Screen):
    def __init__(self, data_manager, **kwargs):
        super().__init__(**kwargs)
        self.name = 'browse'
        self.data_manager = data_manager
        self.search_text = ""
        self.selected_tags = []
        self.sort_by = "name"
        
        self._setup_ui()
        self.update_partners_list()
    
    def _hex_to_rgb(self, hex_color):
        """Convert hex color to RGB tuple"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))
    
    def _setup_ui(self):
        main_layout = BoxLayout(
            orientation='vertical',
            padding=[Theme.GAP_LARGE, Theme.GAP_MEDIUM],
            spacing=Theme.GAP_SMALL
        )
        
        # Header with improved typography
        header_layout = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(90),
            spacing=Theme.GAP_SMALL
        )
        
        self.title = Label(
            text='Browse Robotics Partners',
            font_size=Theme.FONT_SIZE_XLARGE,
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_y=None,
            height=dp(36),
            bold=True,
            halign='center'
        )
        self.title.bind(size=self.title.setter('text_size'))
        header_layout.add_widget(self.title)
        
        self.subtitle = Label(
            text='Find the perfect robotics partner for your project',
            font_size=Theme.FONT_SIZE_MEDIUM,
            color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
            size_hint_y=None,
            height=dp(24),
            halign='center'
        )
        self.subtitle.bind(size=self.subtitle.setter('text_size'))
        header_layout.add_widget(self.subtitle)
        
        main_layout.add_widget(header_layout)
        
        self.search_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(50),
            padding=[dp(4), dp(3)],
            spacing=Theme.GAP_MEDIUM
        )
        
        with self.search_container.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_surface_color()), 1)
            self.search_bg = RoundedRectangle(
                pos=self.search_container.pos,
                size=self.search_container.size,
                radius=[dp(25)]
            )
        
        self.search_container.bind(pos=self.update_search_bg, size=self.update_search_bg)
        
        # Search icon with better positioning
        search_icon = self.create_search_icon()
        self.search_container.add_widget(search_icon)
        
        self.search_input = TextInput(
            hint_text='Search partners or robots...',
            multiline=False,
            background_color=(0, 0, 0, 0),
            foreground_color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            hint_text_color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (0.7,),
            font_size=Theme.FONT_SIZE_MEDIUM,
            padding=[Theme.GAP_MEDIUM, Theme.GAP_MEDIUM]
        )
        self.search_input.bind(text=self.on_search_text)
        
        self.search_container.add_widget(self.search_input)
        main_layout.add_widget(self.search_container)
        
        # Tag filters with improved styling - only add if there are tags
        available_tags = self.data_manager.get_all_tags()
        if available_tags:
            self.tag_chips = TagChips(tags=available_tags)
            self.tag_chips.on_selection_change = [self.on_tag_selection]
            main_layout.add_widget(self.tag_chips)
        else:
            self.tag_chips = None
        
        # Sort controls with enhanced styling
        sort_layout = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(44),
            spacing=Theme.GAP_MEDIUM
        )
        
        self.sort_label = Label(
            text='Sort by:',
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_x=None,
            width=dp(80),
            font_size=Theme.FONT_SIZE_MEDIUM,
            bold=True
        )
        sort_layout.add_widget(self.sort_label)
        
        self.sort_buttons = []
        for sort_type in ['Name', 'Rating', 'Price']:
            btn = Button(
                text=sort_type,
                size_hint_x=None,
                width=dp(90),
                height=dp(36),
                background_normal='',
                background_color=self._hex_to_rgb(Theme.get_surface_color()) + (1,),
                color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
                font_size=Theme.FONT_SIZE_SMALL
            )
            btn.bind(on_press=lambda x, s=sort_type.lower(): self.set_sort(s))
            sort_layout.add_widget(btn)
            self.sort_buttons.append(btn)
        
        # Set default sort button style
        self.sort_buttons[0].background_color = self._hex_to_rgb(Theme.ACCENT) + (1,)
        self.sort_buttons[0].color = self._hex_to_rgb('#FFFFFF') + (1,)
        
        main_layout.add_widget(sort_layout)
        
        # Partners list with better spacing - REMOVED background_color parameter
        self.scroll_view = ScrollView()
        self.partners_layout = BoxLayout(
            orientation='vertical',
            spacing=Theme.GAP_MEDIUM,
            size_hint_y=None,
            padding=[dp(4), Theme.GAP_SMALL]
        )
        self.partners_layout.bind(minimum_height=self.partners_layout.setter('height'))
        
        self.scroll_view.add_widget(self.partners_layout)
        main_layout.add_widget(self.scroll_view)
        
        self.add_widget(main_layout)
    
    def create_search_icon(self):
        search_icon_path = 'assets/search_icon.png'
        icon_container = BoxLayout(
            orientation='horizontal',
            size_hint_x=None,
            width=dp(40),
            padding=[Theme.GAP_MEDIUM, 0, 0, 0]
        )
        icon = Image(
            source=search_icon_path,
            size_hint_x=None,
            width=dp(24),
            allow_stretch=True,
            keep_ratio=True
        )
        icon_container.add_widget(icon)
        return icon_container
    
    def update_search_bg(self, *args):
        container = args[0]
        self.search_bg.pos = container.pos
        self.search_bg.size = container.size
    
    def update_theme(self):
        """Update theme colors for all UI elements"""
        self.title.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        self.subtitle.color = self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,)
        
        self.search_container.canvas.before.clear()
        with self.search_container.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_surface_color()), 1)
            self.search_bg = RoundedRectangle(
                pos=self.search_container.pos,
                size=self.search_container.size,
                radius=[dp(25)]
            )
        
        self.search_input.foreground_color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        self.search_input.hint_text_color = self._hex_to_rgb(Theme.get_text_secondary_color()) + (0.7,)
        
        self.sort_label.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        
        for i, btn in enumerate(self.sort_buttons):
            if ['name', 'rating', 'price'][i] == self.sort_by:
                btn.background_color = self._hex_to_rgb(Theme.ACCENT) + (1,)
                btn.color = self._hex_to_rgb('#FFFFFF') + (1,)
            else:
                btn.background_color = self._hex_to_rgb(Theme.get_surface_color()) + (1,)
                btn.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        
        if self.tag_chips and hasattr(self.tag_chips, 'update_theme'):
            self.tag_chips.update_theme()
        
        self.update_partners_list()
    
    def on_search_text(self, instance, text):
        self.search_text = text
        self.update_partners_list()
    
    def on_tag_selection(self, selected_tags):
        self.selected_tags = selected_tags
        self.update_partners_list()
    
    def set_sort(self, sort_by):
        self.sort_by = sort_by
        
        for i, btn in enumerate(self.sort_buttons):
            if ['name', 'rating', 'price'][i] == sort_by:
                btn.background_color = self._hex_to_rgb(Theme.ACCENT) + (1,)
                btn.color = self._hex_to_rgb('#FFFFFF') + (1,)
            else:
                btn.background_color = self._hex_to_rgb(Theme.get_surface_color()) + (1,)
                btn.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        
        self.update_partners_list()
    
    def update_partners_list(self):
        filtered_partners = self.data_manager.filter_partners(
            self.search_text,
            self.selected_tags,
            self.sort_by
        )
        
        # Clear existing cards
        self.partners_layout.clear_widgets()
        
        status_label = Label(
            text=f"Found {len(filtered_partners)} robotics partners",
            color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
            size_hint_y=None,
            height=dp(36),
            font_size=Theme.FONT_SIZE_MEDIUM,
            halign='center'
        )
        status_label.bind(size=status_label.setter('text_size'))
        self.partners_layout.add_widget(status_label)
        
        if not filtered_partners:
            no_results = Label(
                text='No partners match your search criteria.\nTry adjusting your filters.',
                color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
                size_hint_y=None,
                height=dp(80),
                font_size=Theme.FONT_SIZE_MEDIUM,
                halign='center',
                valign='middle'
            )
            no_results.bind(size=no_results.setter('text_size'))
            self.partners_layout.add_widget(no_results)
            return
        
        for partner in filtered_partners:
            card = PartnerCard()
            card.partner_data = partner
            card.on_card_press = self.go_to_details
            self.partners_layout.add_widget(card)
    
    def go_to_details(self, partner_data):
        self.data_manager.selected_partner = partner_data
        self.manager.transition.direction = 'left'
        self.manager.current = 'details'