from kivy.metrics import dp, sp


class Theme:
    """Theme management class for the Robotics Partner Browser app"""
    
    # Current theme state
    _is_dark_mode = True
    
    # Dark theme colors
    DARK_BG = '#0F1419'
    DARK_SURFACE = '#1A1F2E'
    DARK_SURFACE_VARIANT = '#252B3A'
    DARK_TEXT_PRIMARY = '#FFFFFF'
    DARK_TEXT_SECONDARY = '#B8BCC8'
    
    # Light theme colors
    LIGHT_BG = '#F8F9FA'
    LIGHT_SURFACE = '#FFFFFF'
    LIGHT_SURFACE_VARIANT = '#F1F3F5'
    LIGHT_TEXT_PRIMARY = '#212529'
    LIGHT_TEXT_SECONDARY = '#495057'
    
    # Accent and status colors
    ACCENT = '#FFB700'
    SUCCESS = '#28A745'
    WARNING = '#FFC107'
    ERROR = '#DC3545'
    
    # Border colors
    BORDER_COLOR_LIGHT = '#DEE2E6'
    BORDER_COLOR_DARK = '#343A46'
    
    # Dimensions
    RADIUS = dp(12)
    RADIUS_LARGE = dp(16)
    RADIUS_SMALL = dp(8)
    GAP_SMALL = dp(8)
    GAP_MEDIUM = dp(12)
    GAP_LARGE = dp(16)
    GAP_XLARGE = dp(20)
    
    # Typography
    FONT_SIZE_XLARGE = sp(24)
    FONT_SIZE_LARGE = sp(18)
    FONT_SIZE_MEDIUM = sp(16)
    FONT_SIZE_SMALL = sp(14)
    FONT_SIZE_CAPTION = sp(12)
    
    @classmethod
    def set_theme(cls, is_dark_mode):
        """Set the current theme mode"""
        cls._is_dark_mode = is_dark_mode
    
    @classmethod
    def is_dark_mode(cls):
        """Check if current theme is dark mode"""
        return cls._is_dark_mode
    
    @classmethod
    def get_bg_color(cls):
        """Get background color for current theme"""
        return cls.DARK_BG if cls._is_dark_mode else cls.LIGHT_BG
    
    @classmethod
    def get_surface_color(cls):
        """Get surface color for current theme"""
        return cls.DARK_SURFACE if cls._is_dark_mode else cls.LIGHT_SURFACE
    
    @classmethod
    def get_surface_variant_color(cls):
        """Get surface variant color for current theme"""
        return cls.DARK_SURFACE_VARIANT if cls._is_dark_mode else cls.LIGHT_SURFACE_VARIANT
    
    @classmethod
    def get_text_primary_color(cls):
        """Get primary text color for current theme"""
        return cls.DARK_TEXT_PRIMARY if cls._is_dark_mode else cls.LIGHT_TEXT_PRIMARY
    
    @classmethod
    def get_text_secondary_color(cls):
        """Get secondary text color for current theme"""
        return cls.DARK_TEXT_SECONDARY if cls._is_dark_mode else cls.LIGHT_TEXT_SECONDARY
    
    @classmethod
    def get_border_color(cls):
        """Get border color for current theme"""
        return cls.BORDER_COLOR_DARK if cls._is_dark_mode else cls.BORDER_COLOR_LIGHT