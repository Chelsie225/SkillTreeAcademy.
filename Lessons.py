import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QPushButton, QLabel, QStackedWidget)
from PyQt6.QtCore import Qt, QRect
from PyQt6.QtGui import QPixmap, QPainter


class ClickableImageLabel(QLabel):
    #Custom QLabel that can have clickable regions

    def __init__(self, parent=None):
        super().__init__(parent)
        self.clickable_regions = []
        self.circular_regions = []

    def add_clickable_region(self, rect, callback):
        #Add a clickable rectangular region with a callback
        self.clickable_regions.append((rect, callback))

    def add_circular_region(self, center_x, center_y, radius, callback):
        #Add a clickable circular region with a callback
        self.circular_regions.append((center_x, center_y, radius, callback))

    def mousePressEvent(self, event):
        pos = event.pos()

        #Check circular regions first
        for center_x, center_y, radius, callback in self.circular_regions:
            #Calculate distance from center
            dx = pos.x() - center_x
            dy = pos.y() - center_y
            distance = (dx * dx + dy * dy) ** 0.5
            if distance <= radius:
                callback()
                return

        #Check the rectangular regions
        for rect, callback in self.clickable_regions:
            if rect.contains(pos):
                callback()
                break


class OpacityImageLabel(QLabel):
    #QLabel that displays an image with adjustable opacity

    def __init__(self, image_path, opacity=1.0, parent=None):
        super().__init__(parent)
        self.original_pixmap = QPixmap(image_path)
        self.opacity = opacity
        self.update_pixmap()

    def set_opacity(self, opacity):
        #Set the opacity (0.0 to 1.0)
        self.opacity = opacity
        self.update_pixmap()

    def update_pixmap(self):
        #Update the displayed pixmap with current opacity
        if self.original_pixmap.isNull():
            return

        #Create a new pixmap with alpha channel
        result = QPixmap(self.original_pixmap.size())
        result.fill(Qt.GlobalColor.transparent)

        #Paint the original pixmap with opacity
        painter = QPainter(result)
        painter.setOpacity(self.opacity)
        painter.drawPixmap(0, 0, self.original_pixmap)
        painter.end()

        self.setPixmap(result)


class SpaceViewPage(QWidget):
    #This will display the space page

    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)

        # Create clickable image label
        self.space_image = ClickableImageLabel()
        pixmap = QPixmap("space.png")

        if pixmap.isNull():
            # Fallback if image not found
            self.space_image.setText("Place 'space.png' in the project directory")
            self.space_image.setStyleSheet("background-color: black; color: white; font-size: 20px;")
            self.space_image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        else:
            self.space_image.setPixmap(pixmap)
            self.space_image.setScaledContents(True)

        #Add clickable regions for planets
        #Use circular regions for more accurate planet clicking
        #Image formatting (center_x, center_y, radius, callback)

        #Sun: circular region covering the entire sun body (without flames)
        self.space_image.add_circular_region(225, 325, 175, self.on_sun_clicked)

        #Mercury: small circular region
        self.space_image.add_circular_region(625, 415, 65, self.on_mercury_clicked)

        #Venus: medium circular region
        self.space_image.add_circular_region(870, 390, 80, self.on_venus_clicked)

        #Earth: medium circular region
        self.space_image.add_circular_region(1120, 400, 90, self.on_earth_clicked)

        layout.addWidget(self.space_image)
        self.setLayout(layout)
    #Shows the lessons for each planet as they are clicked
    def on_sun_clicked(self):
        if self.parent_window:
            self.parent_window.show_lesson('sun')

    def on_mercury_clicked(self):
        if self.parent_window:
            self.parent_window.show_lesson('mercury')

    def on_venus_clicked(self):
        if self.parent_window:
            self.parent_window.show_lesson('venus')

    def on_earth_clicked(self):
        if self.parent_window:
            self.parent_window.show_lesson('earth')


class LessonPage(QWidget):
    #Generic lesson page for planets

    def __init__(self, celestial_body, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.celestial_body = celestial_body
        self.current_lesson = 1
        self.lesson_data = self.get_lesson_data()
        self.init_ui()

    def get_lesson_data(self):
        #Return lesson data for each planet
        data = {
            'sun': {
                'image': 'sun.png',
                'color': '#FDB813',
                'lesson1_title': 'Lesson 1: Sun Basics',
                'lesson1_content': """
                <p><b>• Temperature:</b> The Sun’s center is super duper hot, around 27 million°F! It’s like a giant glowing oven in space.</p>
                <p><b>• Size:</b> The Sun is very BIG, about 1.4 million km wide. You could fit 109 Earths across it!</p>
                <p><b>• Composition:</b> It’s mostly made of hydrogen and helium, like a giant cosmic balloon.</p>
                <p><b>• Age:</b> The Sun is around 4.6 billion years old. That is older than all the dinosaurs!</p>
                <p><b>• Type:</b> It’s a yellow star called a “G-type”. Basically, our Sun is a friendly neighborhood star.</p>
                """,
                'lesson2_title': 'Lesson 2: Sun\'s Power',
                'lesson2_content': """
                <p><b>• Energy Source:</b> The Sun shines by smashing hydrogen atoms together in a process called nuclear fusion, it’s like its own energy factory.</p>
                <p><b>• Light Travel Time:</b> Sunlight zooms to Earth in just about 8 minutes and 20 seconds!</p>
                <p><b>• Solar Wind:</b> The Sun blasts tiny particles into space. It's like glitter, but way faster.</p>
                <p><b>• Lifespan:</b> Don’t worry, the Sun will keep shining for another 5 billion years.</p>
                <p><b>• Mass:</b> It’s so massive it holds 99.86% of our whole Solar System’s mass!</p>
                """
            },
            'mercury': {
                'image': 'mercury.png',
                'color': '#8C7853',
                'lesson1_title': 'Lesson 1: Mercury Basics',
                'lesson1_content': """
                <p><b>• Size:</b> Mercury is the smallest planet, 4,879 km wide!</p>
                <p><b>• Distance from Sun:</b> It’s the closest planet to the Sun, only 57.9 million km away.</p>
                <p><b>• Day Length:</b> One day on Mercury takes 59 Earth days, super slow spins!</p>
                <p><b>• Year Length:</b> But it zooms around the Sun in just 88 days. Fast planet!</p>
                <p><b>• Surface:</b> Its rocky, bumpy crust looks just like the Moon.</p>
                """,
                'lesson2_title': 'Lesson 2: Mercury\'s Extremes',
                'lesson2_content': """
                <p><b>• Temperature:</b> Mercury has crazy temperature swings. Freezing cold nights (-173°C) and super hot days (427°C)!</p>
                <p><b>• Atmosphere:</b> It barely has an atmosphere, so there’s nothing to hold in heat.</p>
                <p><b>• Craters:</b> It has a giant crater called the Caloris Basin, 1,550 km wide!</p>
                <p><b>• Core:</b> Mercury has a huge iron core that takes up most of the planet.</p>
                <p><b>• Speed:</b> It orbits the Sun at 47 km per second. It is the fastest planet!</p>
                """
            },
            'venus': {
                'image': 'venus.png',
                'color': '#FFC649',
                'lesson1_title': 'Lesson 1: Venus Basics',
                'lesson1_content': """
                <p><b>• Size:</b> Venus is almost the same size as Earth!</p>
                <p><b>• Distance from Sun:</b> It’s the second planet from the Sun at 108.2 million km away.</p>
                <p><b>• Day Length:</b> A day on Venus lasts 243 Earth days, and it spins backward, weird, right?</p>
                <p><b>• Year Length:</b> A year on Venus is 225 Earth days.</p>
                <p><b>• Brightness:</b> It’s super shiny and the brightest planet in our night sky!</p>
                """,
                'lesson2_title': 'Lesson 2: Venus\'s Hostile Environment',
                'lesson2_content': """
                <p><b>• Temperature:</b> Venus is the hottest planet, a scorching 462°C (hotter than Mercury!).</p>
                <p><b>• Atmosphere:</b> Its air is mostly carbon dioxide with clouds made of acid. Not very cozy.</p>
                <p><b>• Pressure:</b> The air pressure is 92 times stronger than Earth’s, like being deep under the ocean.</p>
                <p><b>• Rotation:</b> Venus is the only planet that spins clockwise!</p>
                <p><b>• Volcanoes:</b> It has over 1,600 huge volcanoes!</p>
                """
            },
            'earth': {
                'image': 'earth.png',
                'color': '#4A90E2',
                'lesson1_title': 'Lesson 1: Earth Basics',
                'lesson1_content': """
                <p><b>• Size:</b> Earth is 12,742 km wide, the perfect size for all kinds of life!</p>
                <p><b>• Distance from Sun:</b> We’re just right at 149.6 million km from the Sun. Not too hot, not too cold.</p>
                <p><b>• Day Length:</b> One Earth spin takes 24 hours, that’s our day!</p>
                <p><b>• Year Length:</b> One trip around the Sun takes 365.25 days.</p>
                <p><b>• Unique Feature:</b> Earth is the only place we know that has life. Lucky us!</p>
                """,
                'lesson2_title': 'Lesson 2: Earth\'s Special Qualities',
                'lesson2_content': """
                <p><b>• Atmosphere:</b> Our air is mostly nitrogen and oxygen, which is perfect for breathing.</p>
                <p><b>• Water:</b> 71% of Earth is covered in oceans, lakes, and rivers. That’s why it looks blue.</p>
                <p><b>• Moon:</b> Earth has one big moon that controls our ocean tides.</p>
                <p><b>• Magnetic Field:</b> A protective shield around Earth keeps harmful Sun rays away.</p>
                <p><b>• Continents:</b> Earth has 7 continents full of amazing animals, plants, and places.</p>
                """
            }
        }

        return data[self.celestial_body]

    def init_ui(self):
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Left side - Planet image with opacity
        self.body_image = OpacityImageLabel(self.lesson_data['image'], opacity=0.3)
        self.body_image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body_image.setMinimumWidth(300)

        # Right side - Lesson content with centered container
        right_widget = QWidget()
        right_layout = QVBoxLayout()

        # Add stretch to center the content vertically
        right_layout.addStretch(1)

        # Create content container with semi-transparent background
        content_container = QWidget()
        content_container.setStyleSheet("""
            QWidget {
                background-color: rgba(26, 26, 46, 0.3);
                border-radius: 15px;
                padding: 30px;
            }
        """)
        content_layout = QVBoxLayout()
        content_layout.setSpacing(20)

        # Lesson title
        self.lesson_title = QLabel("Lesson 1")
        self.lesson_title.setStyleSheet(
            f"font-size: 24px; font-weight: bold; color: {self.lesson_data['color']}; background: transparent;")

        # Lesson content
        self.lesson_content = QLabel()
        self.lesson_content.setWordWrap(True)
        self.lesson_content.setStyleSheet("font-size: 16px; line-height: 1.6; background: transparent;")

        # Button layout
        button_layout = QHBoxLayout()

        self.btn_home = QPushButton("Home")
        self.btn_home.setMinimumSize(120, 40)
        self.btn_home.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 16px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        self.btn_home.clicked.connect(self.on_home_clicked)

        self.btn_action = QPushButton("Next")
        self.btn_action.setMinimumSize(120, 40)
        self.btn_action.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                font-size: 16px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #0b7dda;
            }
        """)
        self.btn_action.clicked.connect(self.on_action_clicked)

        button_layout.addWidget(self.btn_home)
        button_layout.addStretch()
        button_layout.addWidget(self.btn_action)

        #Add widgets to content container
        content_layout.addWidget(self.lesson_title)
        content_layout.addWidget(self.lesson_content)
        content_layout.addLayout(button_layout)
        content_container.setLayout(content_layout)

        #Add content container to right layout
        right_layout.addWidget(content_container)
        right_layout.addStretch(1)

        right_widget.setLayout(right_layout)

        #Add both sides to main layout
        main_layout.addWidget(self.body_image, 1)
        main_layout.addWidget(right_widget, 2)

        self.setLayout(main_layout)
        self.setStyleSheet("background-color: #1a1a2e; color: white;")

        #Update lesson content after all widgets are created
        self.update_lesson_content()

    def update_lesson_content(self):
        #Update lesson content based on current lesson
        if self.current_lesson == 1:
            self.lesson_title.setText(self.lesson_data['lesson1_title'])
            self.lesson_content.setText(self.lesson_data['lesson1_content'])
            self.btn_home.setText("Home")
            self.btn_action.setText("Next")
            self.body_image.set_opacity(0.3)

        elif self.current_lesson == 2:
            self.lesson_title.setText(self.lesson_data['lesson2_title'])
            self.lesson_content.setText(self.lesson_data['lesson2_content'])
            self.btn_home.setText("Previous")
            self.btn_action.setText("Finish")
            self.body_image.set_opacity(0.6)

    def on_home_clicked(self):
        #Handle home/previous button click
        if self.current_lesson == 1:
            #Go back to space view
            if self.parent_window:
                self.parent_window.show_space_view()
        else:
            #Go to previous lesson
            self.current_lesson = 1
            self.update_lesson_content()

    def on_action_clicked(self):
        #Handle next/finish button click
        if self.current_lesson == 1:
            #Go to lesson 2
            self.current_lesson = 2
            self.update_lesson_content()
        else:
            #Go to congratulations page
            if self.parent_window:
                self.parent_window.show_congratulations(self.celestial_body)

    def reset_lesson(self):
        #Reset to lesson 1
        self.current_lesson = 1
        self.update_lesson_content()


class CongratulationsPage(QWidget):
    #Congratulations page after completing lessons

    def __init__(self, celestial_body, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.celestial_body = celestial_body
        self.lesson_data = self.get_lesson_data()
        self.init_ui()

    def get_lesson_data(self):
        #Return data for each Planet
        data = {
            'sun': {'image': 'sun.png', 'name': 'Sun', 'color': '#FDB813'},
            'mercury': {'image': 'mercury.png', 'name': 'Mercury', 'color': '#8C7853'},
            'venus': {'image': 'venus.png', 'name': 'Venus', 'color': '#FFC649'},
            'earth': {'image': 'earth.png', 'name': 'Earth', 'color': '#4A90E2'}
        }
        return data[self.celestial_body]

    def init_ui(self):
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)

        #Left side - Body image at 100% opacity
        self.body_image = OpacityImageLabel(self.lesson_data['image'], opacity=1.0)
        self.body_image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body_image.setMinimumWidth(300)

        #Right side - Congratulations message
        right_widget = QWidget()
        right_layout = QVBoxLayout()

        #Added stretch to center content
        right_layout.addStretch(1)

        #Create content container with semi-transparent background
        content_container = QWidget()
        content_container.setStyleSheet("""
            QWidget {
                background-color: rgba(26, 26, 46, 0.3);
                border-radius: 15px;
                padding: 30px;
            }
        """)
        content_layout = QVBoxLayout()
        content_layout.setSpacing(30)

        #Congratulations message
        congrats_label = QLabel("🎉 Congratulations! 🎉")
        congrats_label.setStyleSheet(
            f"font-size: 36px; font-weight: bold; color: {self.lesson_data['color']}; background: transparent;")
        congrats_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        message_label = QLabel(
            f"You've completed all lessons about {self.lesson_data['name']}!\n\nYou've unlocked the full brilliance of this planet!")
        message_label.setStyleSheet("font-size: 18px; color: white; background: transparent;")
        message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        message_label.setWordWrap(True)

        # Buttons
        button_layout = QHBoxLayout()

        btn_home = QPushButton("Home")
        btn_home.setMinimumSize(120, 40)
        btn_home.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 16px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        btn_home.clicked.connect(self.on_home_clicked)

        btn_previous = QPushButton("Previous")
        btn_previous.setMinimumSize(120, 40)
        btn_previous.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                font-size: 16px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #0b7dda;
            }
        """)
        btn_previous.clicked.connect(self.on_previous_clicked)

        button_layout.addWidget(btn_home)
        button_layout.addStretch()
        button_layout.addWidget(btn_previous)

        #Add widgets to content container
        content_layout.addWidget(congrats_label)
        content_layout.addWidget(message_label)
        content_layout.addLayout(button_layout)
        content_container.setLayout(content_layout)

        #Add content container to right layout
        right_layout.addWidget(content_container)
        right_layout.addStretch(1)

        right_widget.setLayout(right_layout)

        #Add both sides to main layout
        main_layout.addWidget(self.body_image, 1)
        main_layout.addWidget(right_widget, 2)

        self.setLayout(main_layout)
        self.setStyleSheet("background-color: #1a1a2e; color: white;")

    def on_home_clicked(self):
        #Return to space view
        if self.parent_window:
            self.parent_window.show_space_view()

    def on_previous_clicked(self):
        #Return to lesson 2
        if self.parent_window:
            self.parent_window.show_lesson(self.celestial_body)


class AstronomyGame(QMainWindow):
    #Main window for the astronomy game

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Astronomy Lesson Game")
        self.setGeometry(100, 100, 1000, 700)

        #Create stacked widget to manage pages
        self.stacked_widget = QStackedWidget()

        #Create space view
        self.space_view = SpaceViewPage(self)
        self.stacked_widget.addWidget(self.space_view)

        #Dictionary to store lesson and congratulations pages
        self.lesson_pages = {}
        self.congrats_pages = {}

        # Create pages for each Planet
        for body in ['sun', 'mercury', 'venus', 'earth']:
            lesson_page = LessonPage(body, self)
            congrats_page = CongratulationsPage(body, self)

            self.lesson_pages[body] = lesson_page
            self.congrats_pages[body] = congrats_page

            self.stacked_widget.addWidget(lesson_page)
            self.stacked_widget.addWidget(congrats_page)

        self.setCentralWidget(self.stacked_widget)

        # Start with space view
        self.show_space_view()

    def show_space_view(self):
        #Show the main space view page
        #Reset all lessons when returning to space view
        for lesson_page in self.lesson_pages.values():
            lesson_page.reset_lesson()
        self.stacked_widget.setCurrentWidget(self.space_view)

    def show_lesson(self, celestial_body):
        #Show the lesson page for a specific planet
        if celestial_body in self.lesson_pages:
            self.stacked_widget.setCurrentWidget(self.lesson_pages[celestial_body])

    def show_congratulations(self, celestial_body):
        #Show the congratulations page for a specific planet
        if celestial_body in self.congrats_pages:
            self.stacked_widget.setCurrentWidget(self.congrats_pages[celestial_body])


def main():
    app = QApplication(sys.argv)
    game = AstronomyGame()
    game.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
