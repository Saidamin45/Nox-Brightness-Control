import sys
import ctypes
import screen_brightness_control as sbc

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QSlider,
    QPushButton
)


class DarkOverlay(QWidget):
    def __init__(self):
        super().__init__()

        # Make it a frameless always-on-top tool window
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
            | Qt.WindowType.WindowDoesNotAcceptFocus
        )

        # Qt-level mouse transparency
        self.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents,
            True
        )

        # Do not activate or receive focus
        self.setAttribute(
            Qt.WidgetAttribute.WA_ShowWithoutActivating,
            True
        )

        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)

        # Black background
        palette = self.palette()
        palette.setColor(
            QPalette.ColorRole.Window,
            QColor(0, 0, 0)
        )
        self.setPalette(palette)
        self.setAutoFillBackground(True)

        # Cover the primary screen
        screen = QApplication.primaryScreen()
        self.setGeometry(screen.geometry())

        # Start invisible
        self.setWindowOpacity(0.0)

        self.show()

        # IMPORTANT:
        # Make the Windows overlay truly click-through
        self.make_click_through()

    def make_click_through(self):
        """
        Makes the fullscreen overlay ignore mouse input completely.
        Mouse clicks go to the windows underneath.
        """

        if sys.platform == "win32":
            hwnd = int(self.winId())

            GWL_EXSTYLE = -20

            WS_EX_TRANSPARENT = 0x00000020
            WS_EX_LAYERED = 0x00080000
            WS_EX_NOACTIVATE = 0x08000000

            user32 = ctypes.windll.user32

            current_style = user32.GetWindowLongW(
                hwnd,
                GWL_EXSTYLE
            )

            new_style = (
                current_style
                | WS_EX_TRANSPARENT
                | WS_EX_LAYERED
                | WS_EX_NOACTIVATE
            )

            user32.SetWindowLongW(
                hwnd,
                GWL_EXSTYLE,
                new_style
            )

    def set_darkness(self, value):
        """
        value: 0 to 95
        """

        value = max(0, min(95, int(value)))

        # 0 = no filter
        # 95 = very dark filter
        opacity = value / 100.0

        self.setWindowOpacity(opacity)


class ScreenDimmer(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Nox-Brightness-Control")
        self.setFixedSize(480, 330)

        # Create the fullscreen click-through overlay
        self.overlay = DarkOverlay()

        # Main layout
        layout = QVBoxLayout()
        layout.setSpacing(15)

        # =====================================
        # TITLE
        # =====================================

        title = QLabel("Nox Brightness Control")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(
            "font-size: 22px; font-weight: bold;"
        )

        layout.addWidget(title)

        # =====================================
        # GET CURRENT BRIGHTNESS
        # =====================================

        try:
            brightness = sbc.get_brightness()

            if isinstance(brightness, list):
                self.current_brightness = int(brightness[0])
            else:
                self.current_brightness = int(brightness)

        except Exception as e:
            print("Could not get brightness:", e)
            self.current_brightness = 50

        # =====================================
        # SCREEN BRIGHTNESS
        # =====================================

        brightness_header = QHBoxLayout()

        brightness_title = QLabel("Screen Brightness")

        self.brightness_value = QLabel(
            f"{self.current_brightness}%"
        )

        brightness_header.addWidget(brightness_title)
        brightness_header.addStretch()
        brightness_header.addWidget(self.brightness_value)

        layout.addLayout(brightness_header)

        self.brightness_slider = QSlider(
            Qt.Orientation.Horizontal
        )

        self.brightness_slider.setRange(1, 100)
        self.brightness_slider.setValue(
            self.current_brightness
        )

        self.brightness_slider.valueChanged.connect(
            self.change_brightness
        )

        layout.addWidget(self.brightness_slider)

        # =====================================
        # EXTRA DARK FILTER
        # =====================================

        overlay_header = QHBoxLayout()

        overlay_title = QLabel("Extra Dark Filter")

        self.overlay_value = QLabel("0%")

        overlay_header.addWidget(overlay_title)
        overlay_header.addStretch()
        overlay_header.addWidget(self.overlay_value)

        layout.addLayout(overlay_header)

        self.overlay_slider = QSlider(
            Qt.Orientation.Horizontal
        )

        self.overlay_slider.setRange(0, 95)
        self.overlay_slider.setValue(0)

        # Updates immediately while dragging
        self.overlay_slider.valueChanged.connect(
            self.change_overlay
        )

        layout.addWidget(self.overlay_slider)

        # =====================================
        # BUTTONS
        # =====================================

        buttons = QHBoxLayout()

        reset_button = QPushButton("Reset")
        exit_button = QPushButton("Exit")

        reset_button.clicked.connect(self.reset)
        exit_button.clicked.connect(self.exit_app)

        buttons.addWidget(reset_button)
        buttons.addWidget(exit_button)

        layout.addLayout(buttons)

        self.setLayout(layout)

    # =====================================
    # CHANGE BRIGHTNESS
    # =====================================

    def change_brightness(self, value):

        self.brightness_value.setText(
            f"{value}%"
        )

        try:
            sbc.set_brightness(value)

        except Exception as e:
            print("Brightness error:", e)

    # =====================================
    # CHANGE DARK FILTER
    # =====================================

    def change_overlay(self, value):

        # Change opacity instantly
        self.overlay.set_darkness(value)

        # Update percentage instantly
        self.overlay_value.setText(
            f"{value}%"
        )

    # =====================================
    # RESET
    # =====================================

    def reset(self):

        try:
            sbc.set_brightness(100)
        except Exception:
            pass

        # Remove dark filter
        self.overlay.set_darkness(0)

        # Reset sliders
        self.brightness_slider.setValue(100)
        self.overlay_slider.setValue(0)

        # Reset labels
        self.brightness_value.setText("100%")
        self.overlay_value.setText("0%")

    # =====================================
    # EXIT
    # =====================================

    def exit_app(self):

        # Remove overlay first
        self.overlay.setWindowOpacity(0.0)
        self.overlay.close()

        QApplication.quit()

    # =====================================
    # CLOSE WINDOW
    # =====================================

    def closeEvent(self, event):

        # Always remove overlay when app closes
        self.overlay.setWindowOpacity(0.0)
        self.overlay.close()

        event.accept()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = ScreenDimmer()
    window.show()

    sys.exit(app.exec())
