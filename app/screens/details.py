import os
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp

from ..widgets.theme import Theme
from ..widgets.rating_stars import RatingStars, SimpleRatingStars


class DetailsScreen(Screen):
    def __init__(self, data_manager, **kwargs):
        super().__init__(**kwargs)
        self.name = 'details'
        self.data_manager = data_manager
        self.data_manager.bind(selected_partner=self.update_content)
        
        self._setup_ui()
    
    def _hex_to_rgb(self, hex_color):
        """Convert hex color to RGB tuple"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))
    
    def create_back_button(self):
        """Create back button with icon from assets"""
        from kivy.uix.behaviors import ButtonBehavior
        
        class IconBackButton(ButtonBehavior, BoxLayout):
            pass
        
        back_btn = IconBackButton(
            orientation='horizontal',
            size_hint_x=None,
            width=dp(90),
            height=dp(40),
            spacing=dp(6),
            padding=[dp(12), dp(8)]
        )
        
        with back_btn.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_surface_color()), 1)
            back_btn.bg_rect = RoundedRectangle(
                pos=back_btn.pos,
                size=back_btn.size,
                radius=[Theme.RADIUS_SMALL]
            )
        
        def update_bg(instance, value):
            if hasattr(instance, 'bg_rect'):
                instance.bg_rect.pos = instance.pos
                instance.bg_rect.size = instance.size
        
        back_btn.bind(pos=update_bg, size=update_bg)
        
        back_icon_path = 'assets/back_icon.png'
        if os.path.exists(back_icon_path):
            back_icon = Image(
                source=back_icon_path,
                size_hint_x=None,
                width=dp(20),
                allow_stretch=True,
                keep_ratio=True
            )
            back_btn.add_widget(back_icon)
        
        back_text = Label(
            text='Back',
            font_size=dp(13),
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_x=None,
            width=dp(40)
        )
        back_btn.add_widget(back_text)
        
        back_btn.bind(on_press=self.go_back)
        return back_btn
    
    def _setup_ui(self):
        main_layout = BoxLayout(orientation='vertical')
        
        # Header with improved styling
        header_layout = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(100),
            padding=[Theme.GAP_LARGE, Theme.GAP_MEDIUM],
            spacing=Theme.GAP_MEDIUM
        )
        
        # Top row with back button
        top_row = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(40)
        )
        
        self.back_btn = self.create_back_button()
        top_row.add_widget(self.back_btn)
        
        spacer = Label(text='')
        top_row.add_widget(spacer)
        
        header_layout.add_widget(top_row)
        
        # Title with better typography
        self.title_label = Label(
            text='Partner Details',
            font_size=Theme.FONT_SIZE_XLARGE,
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            bold=True,
            halign='center',
            size_hint_y=None,
            height=dp(32)
        )
        self.title_label.bind(size=self.title_label.setter('text_size'))
        header_layout.add_widget(self.title_label)
        
        main_layout.add_widget(header_layout)
        
        # Scrollable content
        scroll = ScrollView()
        self.content_layout = BoxLayout(
            orientation='vertical',
            padding=[Theme.GAP_LARGE, Theme.GAP_MEDIUM],
            spacing=Theme.GAP_LARGE,
            size_hint_y=None
        )
        self.content_layout.bind(minimum_height=self.content_layout.setter('height'))
        
        scroll.add_widget(self.content_layout)
        main_layout.add_widget(scroll)
        
        # Book button with enhanced styling
        button_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(70),
            padding=[Theme.GAP_LARGE, Theme.GAP_MEDIUM]
        )
        
        self.book_btn = Button(
            text='Book Session',
            size_hint_y=None,
            height=dp(52),
            background_normal='',
            background_color=self._hex_to_rgb(Theme.ACCENT) + (1,),
            color=self._hex_to_rgb('#FFFFFF') + (1,),
            font_size=Theme.FONT_SIZE_MEDIUM,
            bold=True
        )
        self.book_btn.bind(on_press=self.go_to_book)
        button_container.add_widget(self.book_btn)
        
        main_layout.add_widget(button_container)
        
        self.add_widget(main_layout)
    
    def update_theme(self):
        """Update theme colors for UI elements"""
        self.title_label.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        
        if hasattr(self, 'back_btn'):
            if hasattr(self.back_btn, 'bg_rect'):
                self.back_btn.canvas.before.clear()
                with self.back_btn.canvas.before:
                    Color(*self._hex_to_rgb(Theme.get_surface_color()), 1)
                    self.back_btn.bg_rect = RoundedRectangle(
                        pos=self.back_btn.pos,
                        size=self.back_btn.size,
                        radius=[Theme.RADIUS_SMALL]
                    )
            
            for child in self.back_btn.children:
                if hasattr(child, 'color') and hasattr(child, 'text'):
                    child.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        self.book_btn.background_color = self._hex_to_rgb(Theme.ACCENT) + (1,)
        self.book_btn.color = self._hex_to_rgb('#FFFFFF') + (1,)
        
        partner = self.data_manager.selected_partner
        if partner:
            self.update_content(None, partner)
    
    def update_content(self, instance, partner_data):
        if not partner_data:
            return
        
        self.content_layout.clear_widgets()
        
        # Hero section with enhanced styling
        hero_layout = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(260),
            spacing=Theme.GAP_MEDIUM,
            padding=[Theme.GAP_LARGE, Theme.GAP_LARGE]
        )
        
        with hero_layout.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_surface_color()), 1)
            self.hero_rect = RoundedRectangle(
                pos=hero_layout.pos,
                size=hero_layout.size,
                radius=[Theme.RADIUS]
            )
        
        hero_layout.bind(pos=self.update_hero_rect, size=self.update_hero_rect)
        
        # Robot image with better sizing
        image_paths = partner_data.get('imgs', [])
        if image_paths and os.path.exists(image_paths[0]):
            hero_image = Image(
                source=image_paths[0],
                size_hint_y=None,
                height=dp(120),
                allow_stretch=True,
                keep_ratio=True
            )
        else:
            hero_image = Label(
                text='🤖',
                font_size=dp(80),
                color=self._hex_to_rgb(Theme.ACCENT) + (1,),
                size_hint_y=None,
                height=dp(120)
            )
        
        hero_layout.add_widget(hero_image)
        
        # Partner name with better typography
        name_label = Label(
            text=partner_data.get('name', ''),
            font_size=Theme.FONT_SIZE_XLARGE,
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_y=None,
            height=dp(36),
            bold=True,
            halign='center'
        )
        name_label.bind(size=name_label.setter('text_size'))
        hero_layout.add_widget(name_label)
        
        # Robot model
        robot_label = Label(
            text=partner_data.get('robot', ''),
            font_size=Theme.FONT_SIZE_LARGE,
            color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
            size_hint_y=None,
            height=dp(28),
            halign='center'
        )
        robot_label.bind(size=robot_label.setter('text_size'))
        hero_layout.add_widget(robot_label)
        
        # Rating and price with better layout
        rating_price_layout = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(36),
            spacing=Theme.GAP_MEDIUM
        )
        
        # Rating widget
        rating = partner_data.get('reliability', 0)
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
        
        rating_price_layout.add_widget(rating_widget)
        
        price_label = Label(
            text=f"${partner_data.get('hourly_usd', 0)}/hour",
            font_size=Theme.FONT_SIZE_LARGE,
            color=self._hex_to_rgb(Theme.ACCENT) + (1,),
            halign='right',
            bold=True,
            size_hint_x=0.4
        )
        price_label.bind(size=price_label.setter('text_size'))
        rating_price_layout.add_widget(price_label)
        
        hero_layout.add_widget(rating_price_layout)
        self.content_layout.add_widget(hero_layout)
        
        # Specifications with improved styling
        specs_title = Label(
            text='Specifications',
            font_size=Theme.FONT_SIZE_LARGE,
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_y=None,
            height=dp(36),
            halign='left',
            bold=True
        )
        specs_title.bind(size=specs_title.setter('text_size'))
        self.content_layout.add_widget(specs_title)
        
        # Specs container with background
        specs_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            padding=[Theme.GAP_LARGE, Theme.GAP_MEDIUM],
            spacing=Theme.GAP_SMALL
        )
        
        with specs_container.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_surface_variant_color()), 1)
            self.specs_rect = RoundedRectangle(
                pos=specs_container.pos,
                size=specs_container.size,
                radius=[Theme.RADIUS]
            )
        
        specs_container.bind(pos=self.update_specs_rect, size=self.update_specs_rect)
        
        specs_grid = GridLayout(
            cols=2,
            size_hint_y=None,
            spacing=Theme.GAP_MEDIUM,
            row_default_height=dp(30)
        )
        
        specs = partner_data.get('specs', {})
        for key, value in specs.items():
            key_label = Label(
                text=key.replace('_', ' ').title() + ':',
                color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
                halign='left',
                font_size=Theme.FONT_SIZE_SMALL
            )
            key_label.bind(size=key_label.setter('text_size'))
            value_label = Label(
                text=str(value),
                color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
                halign='left',
                font_size=Theme.FONT_SIZE_SMALL,
                bold=True
            )
            value_label.bind(size=value_label.setter('text_size'))
            specs_grid.add_widget(key_label)
            specs_grid.add_widget(value_label)
        
        specs_grid.height = len(specs) * dp(40)
        specs_container.height = specs_grid.height + dp(20)  # padding
        specs_container.add_widget(specs_grid)
        
        self.content_layout.add_widget(specs_container)
        
        # Tags with improved styling
        if partner_data.get('tags'):
            tags_title = Label(
                text='Tags',
                font_size=Theme.FONT_SIZE_LARGE,
                color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
                size_hint_y=None,
                height=dp(36),
                halign='left',
                bold=True
            )
            tags_title.bind(size=tags_title.setter('text_size'))
            self.content_layout.add_widget(tags_title)
            
            tags_text = ' • '.join(partner_data['tags'])
            tags_label = Label(
                text=tags_text,
                color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
                size_hint_y=None,
                height=dp(30),
                halign='left',
                font_size=Theme.FONT_SIZE_SMALL
            )
            tags_label.bind(size=tags_label.setter('text_size'))
            self.content_layout.add_widget(tags_label)
    
    def update_hero_rect(self, *args):
        if hasattr(self, 'hero_rect'):
            layout = args[0]
            self.hero_rect.pos = layout.pos
            self.hero_rect.size = layout.size
    
    def update_specs_rect(self, *args):
        if hasattr(self, 'specs_rect'):
            layout = args[0]
            self.specs_rect.pos = layout.pos
            self.specs_rect.size = layout.size
    
    def go_back(self, instance):
        self.manager.transition.direction = 'right'
        self.manager.current = 'browse'
    
    def go_to_book(self, instance):
        self.manager.transition.direction = 'left'
        self.manager.current = 'book'