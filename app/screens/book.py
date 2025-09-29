import os
from datetime import datetime, timedelta

from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.slider import Slider
from kivy.uix.scrollview import ScrollView
from kivy.uix.image import Image
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp

from ..widgets.theme import Theme
from ..widgets.toast import show_toast

class BookScreen(Screen):
    def __init__(self, data_manager, **kwargs):
        super().__init__(**kwargs)
        self.name = 'book'
        self.data_manager = data_manager
        self.data_manager.bind(selected_partner=self.update_content)
        
        self.duration_hours = 1.0
        self._setup_ui()
        self._set_default_datetime()
    
    def _hex_to_rgb(self, hex_color):
        """Convert hex color to RGB tuple"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4))

    def _set_default_datetime(self):
        """Set reasonable default date and time"""
        tomorrow = datetime.now() + timedelta(days=1)
        default_date = tomorrow.strftime("%Y-%m-%d")
        default_time = "14:00"  # 2:00 PM
        
        # Set defaults when inputs are created
        if hasattr(self, 'date_input'):
            self.date_input.text = default_date
        if hasattr(self, 'time_input'):
            self.time_input.text = default_time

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
            text='Book Session',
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
        
        # Scrollable content with better spacing
        scroll = ScrollView()
        content_layout = BoxLayout(
            orientation='vertical',
            padding=[Theme.GAP_LARGE, Theme.GAP_MEDIUM],
            spacing=Theme.GAP_LARGE,
            size_hint_y=None
        )
        content_layout.bind(minimum_height=content_layout.setter('height'))
        
        # Partner info section with enhanced styling - NO BORDER LINES
        self.partner_info_section = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(120),
            spacing=Theme.GAP_MEDIUM,
            padding=[Theme.GAP_LARGE, Theme.GAP_MEDIUM]
        )
        
        with self.partner_info_section.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_surface_color()), 1)
            self.partner_rect = RoundedRectangle(
                pos=self.partner_info_section.pos,
                size=self.partner_info_section.size,
                radius=[Theme.RADIUS]
            )
        
        self.partner_info_section.bind(pos=self.update_partner_rect, size=self.update_partner_rect)
        content_layout.add_widget(self.partner_info_section)
        
        # Session details form with improved layout
        self.form_title = Label(
            text='Session Details',
            font_size=Theme.FONT_SIZE_LARGE,
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_y=None,
            height=dp(36),
            padding=[0, Theme.GAP_LARGE],
            bold=True,
            halign='left'
        )
        self.form_title.bind(size=self.form_title.setter('text_size'))
        content_layout.add_widget(self.form_title)
        
        # Date and time inputs with better styling
        datetime_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(120),
            spacing=Theme.GAP_SMALL
        )
        
        # Date input
        self.date_label = Label(
            text='Date',
            font_size=Theme.FONT_SIZE_SMALL,
            color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
            size_hint_y=None,
            height=dp(20),
            halign='left'
        )
        self.date_label.bind(size=self.date_label.setter('text_size'))
        datetime_container.add_widget(self.date_label)
        
        self.date_input = TextInput(
            hint_text='YYYY-MM-DD',
            multiline=False,
            size_hint_y=None,
            height=dp(44),
            background_normal='',
            background_color=self._hex_to_rgb(Theme.get_surface_variant_color()) + (1,),
            foreground_color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            font_size=Theme.FONT_SIZE_MEDIUM,
            padding=[Theme.GAP_MEDIUM, Theme.GAP_MEDIUM]
        )
        datetime_container.add_widget(self.date_input)
        
        # Time input
        self.time_label = Label(
            text='Time',
            font_size=Theme.FONT_SIZE_SMALL,
            color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
            size_hint_y=None,
            height=dp(20),
            halign='left'
        )
        self.time_label.bind(size=self.time_label.setter('text_size'))
        datetime_container.add_widget(self.time_label)
        
        self.time_input = TextInput(
            hint_text='HH:MM',
            multiline=False,
            size_hint_y=None,
            height=dp(44),
            background_normal='',
            background_color=self._hex_to_rgb(Theme.get_surface_variant_color()) + (1,),
            foreground_color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            font_size=Theme.FONT_SIZE_MEDIUM,
            padding=[Theme.GAP_MEDIUM, Theme.GAP_MEDIUM]
        )
        datetime_container.add_widget(self.time_input)
        
        content_layout.add_widget(datetime_container)
        
        # Duration slider with better styling
        self.duration_title = Label(
            text='Session Duration',
            font_size=Theme.FONT_SIZE_MEDIUM,
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_y=None,
            height=dp(32),
            bold=True,
            halign='left'
        )
        self.duration_title.bind(size=self.duration_title.setter('text_size'))
        content_layout.add_widget(self.duration_title)
        
        duration_layout = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(50),
            spacing=Theme.GAP_MEDIUM
        )
        
        self.duration_slider = Slider(
            min=0.5,
            max=8.0,
            value=1.0,
            step=0.5,
            size_hint_x=0.7
        )
        self.duration_slider.bind(value=self.on_duration_change)
        duration_layout.add_widget(self.duration_slider)
        
        self.duration_label = Label(
            text='1.0 hours',
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_x=0.3,
            font_size=Theme.FONT_SIZE_MEDIUM,
            bold=True
        )
        duration_layout.add_widget(self.duration_label)
        
        content_layout.add_widget(duration_layout)
        
        # Cost summary with enhanced styling - NO BORDER LINES
        self.cost_title = Label(
            text='Cost Summary',
            font_size=Theme.FONT_SIZE_MEDIUM,
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_y=None,
            height=dp(32),
            bold=True,
            halign='left'
        )
        self.cost_title.bind(size=self.cost_title.setter('text_size'))
        content_layout.add_widget(self.cost_title)
        
        self.cost_layout = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(110),
            spacing=Theme.GAP_SMALL,
            padding=[Theme.GAP_LARGE, Theme.GAP_MEDIUM]
        )
        
        with self.cost_layout.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_surface_color()), 1)
            self.cost_rect = RoundedRectangle(
                pos=self.cost_layout.pos,
                size=self.cost_layout.size,
                radius=[Theme.RADIUS]
            )
        
        self.cost_layout.bind(pos=self.update_cost_rect, size=self.update_cost_rect)
        
        self.hourly_rate = Label(
            text='Hourly Rate: $0/hour',
            color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
            size_hint_y=None,
            height=dp(24),
            font_size=Theme.FONT_SIZE_SMALL,
            halign='left'
        )
        self.hourly_rate.bind(size=self.hourly_rate.setter('text_size'))
        self.cost_layout.add_widget(self.hourly_rate)
        
        self.duration_cost = Label(
            text='Duration: 1.0 hours',
            color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
            size_hint_y=None,
            height=dp(24),
            font_size=Theme.FONT_SIZE_SMALL,
            halign='left'
        )
        self.duration_cost.bind(size=self.duration_cost.setter('text_size'))
        self.cost_layout.add_widget(self.duration_cost)
        
        self.total_cost = Label(
            text='Total: $0.00',
            color=self._hex_to_rgb(Theme.ACCENT) + (1,),
            size_hint_y=None,
            height=dp(28),
            font_size=Theme.FONT_SIZE_LARGE,
            bold=True,
            halign='left'
        )
        self.total_cost.bind(size=self.total_cost.setter('text_size'))
        self.cost_layout.add_widget(self.total_cost)
        
        content_layout.add_widget(self.cost_layout)
        
        scroll.add_widget(content_layout)
        main_layout.add_widget(scroll)
        
        # Confirm booking button with enhanced styling
        button_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(70),
            padding=[Theme.GAP_LARGE, Theme.GAP_MEDIUM]
        )
        
        self.confirm_btn = Button(
            text='Confirm Booking',
            size_hint_y=None,
            height=dp(52),
            background_normal='',
            background_color=self._hex_to_rgb(Theme.ACCENT) + (1,),
            color=self._hex_to_rgb('#FFFFFF') + (1,),
            font_size=Theme.FONT_SIZE_MEDIUM,
            bold=True
        )
        self.confirm_btn.bind(on_press=self.confirm_booking)
        button_container.add_widget(self.confirm_btn)
        
        main_layout.add_widget(button_container)
        
        # Set default values after widgets are created
        self._set_default_datetime()
        
        self.add_widget(main_layout)
    
    def update_theme(self):
        """Update theme colors for UI elements"""
        self.title_label.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        self.form_title.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        self.date_label.color = self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,)
        self.time_label.color = self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,)
        self.duration_title.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        self.cost_title.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        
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
        
        self.date_input.background_color = self._hex_to_rgb(Theme.get_surface_variant_color()) + (1,)
        self.date_input.foreground_color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        self.date_input.hint_text_color = self._hex_to_rgb(Theme.get_text_secondary_color()) + (0.8,)
        
        self.time_input.background_color = self._hex_to_rgb(Theme.get_surface_variant_color()) + (1,)
        self.time_input.foreground_color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        self.time_input.hint_text_color = self._hex_to_rgb(Theme.get_text_secondary_color()) + (0.8,)
        
        self.duration_label.color = self._hex_to_rgb(Theme.get_text_primary_color()) + (1,)
        
        self.hourly_rate.color = self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,)
        self.duration_cost.color = self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,)
        self.total_cost.color = self._hex_to_rgb(Theme.ACCENT) + (1,)
        
        self.confirm_btn.background_color = self._hex_to_rgb(Theme.ACCENT) + (1,)
        self.confirm_btn.color = self._hex_to_rgb('#FFFFFF') + (1,)
        self.partner_info_section.canvas.before.clear()
        with self.partner_info_section.canvas.before:
            Color(*self._hex_to_rgb(Theme.get_surface_color()), 1)
            self.partner_rect = RoundedRectangle(
                pos=self.partner_info_section.pos,
                size=self.partner_info_section.size,
                radius=[Theme.RADIUS]
            )
        
        if hasattr(self, 'cost_layout'):
            self.cost_layout.canvas.before.clear()
            with self.cost_layout.canvas.before:
                Color(*self._hex_to_rgb(Theme.get_surface_color()), 1)
                self.cost_rect = RoundedRectangle(
                    pos=self.cost_layout.pos,
                    size=self.cost_layout.size,
                    radius=[Theme.RADIUS]
                )
        
        partner = self.data_manager.selected_partner
        if partner:
            self.update_content(None, partner)
    
    def update_partner_rect(self, *args):
        if hasattr(self, 'partner_rect'):
            layout = self.partner_info_section
            self.partner_rect.pos = layout.pos
            self.partner_rect.size = layout.size
    
    def update_cost_rect(self, *args):
        if hasattr(self, 'cost_rect'):
            layout = args[0]
            self.cost_rect.pos = layout.pos
            self.cost_rect.size = layout.size
    
    def on_duration_change(self, instance, value):
        self.duration_hours = value
        self.duration_label.text = f'{value:.1f} hours'
        self.update_cost_summary()
    
    def update_content(self, instance, partner_data):
        if not partner_data:
            return
        
        # Clear existing partner info
        self.partner_info_section.clear_widgets()
        
        # Partner name with better styling
        partner_name = Label(
            text=partner_data.get('name', 'Unknown Partner'),
            font_size=Theme.FONT_SIZE_LARGE,
            color=self._hex_to_rgb(Theme.get_text_primary_color()) + (1,),
            size_hint_y=None,
            height=dp(28),
            bold=True,
            halign='left'
        )
        partner_name.bind(size=partner_name.setter('text_size'))
        self.partner_info_section.add_widget(partner_name)
        
        # Robot info with improved styling for light mode
        robot_info = Label(
            text=partner_data.get('robot', 'Unknown Robot'),
            font_size=Theme.FONT_SIZE_MEDIUM,
            color=self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,),
            size_hint_y=None,
            height=dp(24),
            halign='left',
            italic=True
        )
        robot_info.bind(size=robot_info.setter('text_size'))
        self.partner_info_section.add_widget(robot_info)
        
        # Hourly rate
        hourly_rate = partner_data.get('hourly_usd', 0)
        rate_info = Label(
            text=f'${hourly_rate}/hour',
            font_size=Theme.FONT_SIZE_LARGE,
            color=self._hex_to_rgb(Theme.ACCENT) + (1,),
            size_hint_y=None,
            height=dp(28),
            bold=True,
            halign='left'
        )
        rate_info.bind(size=rate_info.setter('text_size'))
        self.partner_info_section.add_widget(rate_info)
        
        self.update_cost_summary()
    
    def update_cost_summary(self):
        partner = self.data_manager.selected_partner
        if not partner:
            return
        
        hourly_rate = partner.get('hourly_usd', 0)
        total = hourly_rate * self.duration_hours
        
        self.hourly_rate.text = f'Hourly Rate: ${hourly_rate}/hour'
        self.hourly_rate.color = self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,)
        
        self.duration_cost.text = f'Duration: {self.duration_hours:.1f} hours'
        self.duration_cost.color = self._hex_to_rgb(Theme.get_text_secondary_color()) + (1,)
        
        self.total_cost.text = f'Total: ${total:.2f}'
        self.total_cost.color = self._hex_to_rgb(Theme.ACCENT) + (1,)
    
    def confirm_booking(self, instance):
        partner = self.data_manager.selected_partner
        if not partner:
            return
        
        # Get date and time values (use defaults if empty)
        date_text = self.date_input.text or self.date_input.hint_text
        time_text = self.time_input.text or self.time_input.hint_text
        
        # If still using hint text, set reasonable defaults
        if date_text == 'YYYY-MM-DD':
            tomorrow = datetime.now() + timedelta(days=1)
            date_text = tomorrow.strftime("%Y-%m-%d")
        if time_text == 'HH:MM':
            time_text = "14:00"
        
        # Show confirmation toast without broken icons
        message = f"Session booked with {partner.get('name', '')} for {date_text} at {time_text}!"
        show_toast(self, message, duration=4.0)
        
        # Navigate back to browse after delay
        from kivy.clock import Clock
        def go_to_browse(dt):
            self.manager.transition.direction = 'right'
            self.manager.current = 'browse'
        Clock.schedule_once(go_to_browse, 2.5)
    
    def go_back(self, instance):
        self.manager.transition.direction = 'right'
        self.manager.current = 'details'