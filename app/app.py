from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle
from kivy.metrics import dp

from .screens.browse import BrowseScreen
from .screens.details import DetailsScreen
from .screens.book import BookScreen
from .utils.data_manager import DataManager
from .widgets.theme import Theme


class RoboticsPartnerApp(App):
    def __init__(self):
        super().__init__()
        self.data_manager = DataManager()
        Theme.set_theme(True)  # Start with dark mode
    
    def build(self):
        self.title = "Robotics Partner Browser"
        
        self.main_layout = BoxLayout(orientation='vertical')
        self._setup_background()
        self._create_header()
        self._setup_screen_manager()
        
        return self.main_layout
    
    def _setup_background(self):
        """Setup main layout background with theme support"""
        with self.main_layout.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_bg_color()), 1)
            self.rect = Rectangle(size=self.main_layout.size, pos=self.main_layout.pos)
        self.main_layout.bind(size=self._update_rect, pos=self._update_rect)
    
    def _setup_screen_manager(self):
        """Setup screen manager and add all screens"""
        self.screen_manager = ScreenManager(transition=SlideTransition())
        
        self.browse_screen = BrowseScreen(self.data_manager)
        self.details_screen = DetailsScreen(self.data_manager)
        self.book_screen = BookScreen(self.data_manager)
        
        self.screen_manager.add_widget(self.browse_screen)
        self.screen_manager.add_widget(self.details_screen)
        self.screen_manager.add_widget(self.book_screen)
        
        self.main_layout.add_widget(self.screen_manager)
    
    def navigate_to(self, screen_name, direction='left'):
        """Navigate to a screen with specified direction"""
        self.screen_manager.transition.direction = direction
        self.screen_manager.current = screen_name
    
    def _create_header(self):
        """Create header with title and theme toggle"""
        header = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(70),
            padding=[Theme.GAP_LARGE, Theme.GAP_MEDIUM],
            spacing=Theme.GAP_MEDIUM
        )
        
        # Left spacer for centering
        header.add_widget(Label(text='', size_hint_x=None, width=dp(80)))
        
        # App title
        self.app_title = Label(
            text='Robotics Partner Browser',
            font_size=Theme.FONT_SIZE_LARGE,
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            bold=True,
            halign='center'
        )
        self.app_title.bind(size=self.app_title.setter('text_size'))
        header.add_widget(self.app_title)
        
        # Theme toggle button
        self.theme_toggle = ToggleButton(
            text='LIGHT' if Theme.is_dark_mode() else 'DARK',
            size_hint_x=None,
            width=dp(80),
            height=dp(40),
            background_normal='',
            background_down='',
            state='down' if Theme.is_dark_mode() else 'normal',
            font_size=Theme.FONT_SIZE_CAPTION
        )
        self._update_theme_button()
        self.theme_toggle.bind(on_press=self.toggle_theme)
        header.add_widget(self.theme_toggle)
        
        self.main_layout.add_widget(header)
    
    def _update_theme_button(self):
        """Update theme button appearance"""
        self.theme_toggle.text = 'LIGHT' if Theme.is_dark_mode() else 'DARK'
        self.theme_toggle.background_color = self._hex_to_rgb(Theme.get_surface_color()) + (1,)
        self.theme_toggle.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
    
    def _hex_to_rgb(self, hex_color):
        """Convert hex color to RGB tuple"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))
    
    def _update_rect(self, instance, value):
        """Update background rectangle position and size"""
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def toggle_theme(self, instance):
        """Toggle between light and dark themes"""
        Theme.set_theme(not Theme.is_dark_mode())
        
        self._update_theme_button()
        self.app_title.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        
        self.main_layout.canvas.before.clear()
        with self.main_layout.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_bg_color()), 1)
            self.rect = Rectangle(size=self.main_layout.size, pos=self.main_layout.pos)
        
        self._update_screens_theme()
    
    def _update_screens_theme(self):
        """Update theme for all screens"""
        screens = [self.browse_screen, self.details_screen, self.book_screen]
        for screen in screens:
            if hasattr(screen, 'update_theme'):
                screen.update_theme()