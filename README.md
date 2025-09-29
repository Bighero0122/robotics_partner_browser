# Robotics Partner Browser

A modern Kivy application for browsing robotics partners and booking sessions. Built entirely in Python with no .kv files, featuring a clean Material Design-inspired interface with dark/light theme support.

## Features

- **Browse Partners**: Search, filter by tags, and sort by rating or price
- **Partner Details**: View detailed specifications and hero images
- **Session Booking**: Date/time/duration selection with real-time cost calculation
- **Theme Support**: Toggle between dark and light modes
- **Responsive Design**: Clean, modern UI with smooth animations
- **Reusable Components**: Modular widget architecture

## Quick Start

### Prerequisites

- Python 3.10 or 3.11
- Kivy 2.3+

### Installation & Run

```bash
# Clone or extract the project
cd robotics_partner_browser

# Install dependencies
pip install kivy

# Run the application
python main.py
```

## Reusable Widgets

The application implements 5+ reusable widgets that can be easily integrated into other projects:

### 1. **PartnerCard** (`app/widgets/partner_card.py`)

A comprehensive card component displaying partner information with image, name, robot type, rating, and pricing.

**Usage:**

```python
from app.widgets.partner_card import PartnerCard

card = PartnerCard()
card.partner_data = {
    "name": "LabX Robotics",
    "robot": "Unitree G1 EDU",
    "hourly_usd": 25,
    "reliability": 4.7,
    "tags": ["ROS2", "Manipulator"],
    "imgs": ["assets/g1_thumb.png"]
}
card.on_card_press = self.handle_card_click
```

### 2. **RatingStars** (`app/widgets/rating_stars.py`)

Displays star ratings with support for fractional ratings and optional numeric display.

**Usage:**

```python
from app.widgets.rating_stars import RatingStars

rating = RatingStars(
    rating=4.7,
    max_stars=5,
    show_number=True
)
```

### 3. **TagChips** (`app/widgets/tag_chips.py`)

Interactive tag selection component with horizontal scrolling and selection state management.

**Usage:**

```python
from app.widgets.tag_chips import TagChips

chips = TagChips()
chips.tags = ["ROS2", "Mobile", "Arm", "Outdoor"]
chips.on_selection_change.append(self.handle_tag_selection)
```

### 4. **Toast** (`app/widgets/toast.py`)

Animated notification system with customizable duration and smooth animations.

**Usage:**

```python
from app.widgets.toast import show_toast

show_toast(parent_widget, "Booking confirmed!", duration=3.0)
```

### 5. **Theme** (`app/widgets/theme.py`)

Centralized theme management system supporting dark/light modes with consistent color schemes.

**Usage:**

```python
from app.widgets.theme import Theme

# Get current theme colors
bg_color = Theme.get_bg_color()
text_color = Theme.get_text_primary_color()

# Toggle theme
Theme.set_theme(not Theme.is_dark_mode())
```

## Architecture

### Project Structure

```
robotics_partner_browser/
├── main.py                     # Application entry point
├── app/
│   ├── app.py                 # Main application class
│   ├── screens/               # Screen implementations
│   │   ├── browse.py         # Partner browsing with search/filter
│   │   ├── details.py        # Partner details view
│   │   └── book.py           # Session booking interface
│   ├── widgets/              # Reusable components
│   │   ├── partner_card.py   # Partner information card
│   │   ├── rating_stars.py   # Star rating display
│   │   ├── tag_chips.py      # Interactive tag selection
│   │   ├── toast.py          # Notification system
│   │   └── theme.py          # Theme management
│   └── utils/
│       └── data_manager.py   # Data loading and state management
├── data/
│   └── partners.json         # Partner data
└── assets/                   # Images and resources
```

### Screen Flow

1. **Browse Screen**: Main interface with partner cards, search, and filtering
2. **Details Screen**: Detailed partner view with specifications and booking CTA
3. **Book Screen**: Session booking with date/time selection and cost calculation

## UX Design Decisions

### Visual Design Philosophy

The application follows a **clean, modern design** inspired by Modulr's visual identity, emphasizing readability and ease of use. Key decisions include:

- **Consistent Spacing**: Using dp-based measurements (8dp, 12dp, 16dp grid) for predictable layouts
- **Subtle Animations**: Non-blocking transitions that enhance rather than distract from the user experience
- **Color Hierarchy**: Clear visual hierarchy using the Modulr yellow accent (#FFB700) for primary actions and muted backgrounds for content focus

### Interaction Patterns

- **Progressive Disclosure**: Information is revealed contextually (browse → details → booking)
- **Immediate Feedback**: Real-time search filtering, cost calculations, and visual state changes
- **Error Prevention**: Input validation and clear visual cues prevent user errors

### Theme Implementation Trade-offs

The dual-theme approach required careful consideration of contrast ratios and accessibility. The dark theme uses a custom dark blue (#0F1419) instead of pure black for reduced eye strain, while the light theme ensures WCAG AA compliance for text contrast.

## Technical Highlights

- **Pure Python Implementation**: No .kv files, demonstrating advanced Kivy programming
- **Modular Architecture**: Highly reusable components with clear separation of concerns
- **State Management**: Efficient use of Kivy Properties for reactive UI updates
- **Performance Optimized**: Smooth scrolling and responsive interactions
- **Theme-Aware Components**: All widgets automatically adapt to theme changes

## Screenshots

### Dark Theme - Browse Screen

![Browse Screen](screenshots/browse_dark.png)

### Light Theme - Details Screen

![Details Screen](screenshots/details_light.png)

### Booking Interface

![Booking Screen](screenshots/booking.png)

## Development Notes

### Code Quality

- **Clean Architecture**: Separation of concerns with dedicated managers for data and theming
- **Error Handling**: Graceful fallbacks for missing images and malformed data
- **Performance**: Efficient canvas operations and minimal redraws
- **Maintainability**: Consistent naming conventions and comprehensive documentation

### Extensibility

The widget system is designed for easy extension. New widgets can inherit from the base theme system and automatically support dark/light modes. The data manager can be easily extended to support network operations or different data sources.

---
