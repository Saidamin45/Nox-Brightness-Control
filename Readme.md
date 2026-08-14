# Nox Brightness Control

A simple Python desktop application for controlling screen brightness and applying a click-through extra dark filter.

Nox Brightness Control is designed for situations where your computer's minimum brightness is still too bright, especially when using your computer at night or in low-light environments.

## Features

*  Control system screen brightness
*  Apply an extra dark overlay filter
*  Adjust brightness and darkness in real time
*  Click-through overlay that does not block mouse interaction
*  Overlay does not capture keyboard focus
*  Always-on-top dark filter
*  Reset brightness and filter settings
*  Automatically removes the overlay when the application closes
*  Simple and user-friendly PyQt6 interface

## How It Works

Nox Brightness Control provides two separate controls for managing your display.

### Screen Brightness

The brightness slider controls the actual monitor brightness using the `screen-brightness-control` Python library.

### Extra Dark Filter

The Extra Dark Filter adds a transparent black overlay over the screen, allowing the display to become darker than the system's normal minimum brightness.

The overlay is designed to be click-through, so you can continue using your computer normally while the filter is active:

* Click and interact with applications
* Move the mouse freely
* Scroll pages
* Type on the keyboard
* Drag and move windows
* Browse the internet
* Use other applications normally

## Technologies Used

* Python
* PyQt6
* `screen-brightness-control`
* `ctypes`

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/saidamin45/Nox-Brightness-Control.git
cd Nox-Brightness-Control
```

### 2. Install Dependencies

Using `requirements.txt`:

```bash
pip install -r requirements.txt
```

Or install the dependencies directly:

```bash
pip install PyQt6 screen-brightness-control
```

## Running the Application

Run the application with:

```bash
python main.py
```

## Requirements

* Python 3.9 or later
* PyQt6
* `screen-brightness-control`
* Windows recommended for native click-through overlay functionality

## requirements.txt

Install all dependencies with:

```bash
pip install -r requirements.txt
```

## Project Structure

```text
Nox-Brightness-Control/
│
├── main.py
├── requirements.txt
├── README.md
└── screenshots/
```

## Future Improvements
Expectations:

* Multi-monitor support
* System tray integration
* Start automatically with Windows
* Save user brightness and filter preferences
* Keyboard shortcuts
* Dark and light application themes
* Custom overlay colors
* Scheduled screen dimming
* Blue light filter
* Cross-platform support

## Why Nox Brightness Control?

Some computers and monitors do not become dark enough even when the system brightness is set to its lowest level.

Nox Brightness Control solves this problem by combining normal system brightness control with an additional transparent dark overlay. This provides greater control over screen darkness while allowing you to continue interacting with your computer normally.

## Contributing

Contributions, suggestions, and improvements are welcome.


## License

Nox Brightness Control is open-source software. You are welcome to:

⭐ Star the repository
🐛 Report bugs
💡 Suggest new features
🔧 Submit improvements
🍴 Fork the project
📖 Improve the documentation

Contributions are always welcome!

Connect With Me

If you like this project or want to discuss improvements, feel free to connect with me:

GitHub: https://github.com/Saidamin45
LinkedIn:https://www.linkedin.com/in/said-amin-349b7a284/
Repository: https://github.com/Saidamin45/Nox-Brightness-Control

If you find Nox Brightness Control useful, consider giving the repository a ⭐ on GitHub.

## About

**Nox Brightness Control** is a Python desktop application for controlling screen brightness and applying a click-through extra dark filter.


