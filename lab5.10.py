import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt


class SimpleGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Простейший PyQt5 GUI")
        self.setFixedSize(1200, 960)

        main_layout = QVBoxLayout()

        title_label = QLabel("Пример интерфейса на PyQt5")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 32px; font-weight: bold; padding: 28px;")
        main_layout.addWidget(title_label)

        input_layout = QHBoxLayout()
        input_label = QLabel("Введите текст:")
        input_label.setStyleSheet("font-size: 24px;")
        self.text_input = QLineEdit()
        self.text_input.setPlaceholderText("Введите что-нибудь...")
        self.text_input.setStyleSheet("font-size: 24px; padding: 16px;")
        input_layout.addWidget(input_label)
        input_layout.addWidget(self.text_input)
        main_layout.addLayout(input_layout)

        button_layout = QHBoxLayout()

        self.show_button = QPushButton("Показать текст")
        self.show_button.setStyleSheet("font-size: 20px; padding: 16px 24px;")
        self.show_button.clicked.connect(self.show_text)

        self.clear_button = QPushButton("Очистить")
        self.clear_button.setStyleSheet("font-size: 20px; padding: 16px 24px;")
        self.clear_button.clicked.connect(self.clear_text)

        button_layout.addWidget(self.show_button)
        button_layout.addWidget(self.clear_button)
        main_layout.addLayout(button_layout)

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setStyleSheet("font-size: 20px;")
        main_layout.addWidget(self.output_text)

        self.status_label = QLabel("Готово")
        self.status_label.setStyleSheet("font-size: 28px; padding: 22px; background-color: #f0f0f0;")
        main_layout.addWidget(self.status_label)

        self.setLayout(main_layout)

    def show_text(self):
        text = self.text_input.text()
        if text:
            self.output_text.append(f"Вы ввели: {text}")
            self.status_label.setText(f"Текст показан: {text[:20]}...")
            self.text_input.clear()
        else:
            QMessageBox.warning(self, "Предупреждение", "Пожалуйста, введите текст!")

    def clear_text(self):
        self.output_text.clear()
        self.text_input.clear()
        self.status_label.setText("Текст очищен")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = SimpleGUI()
    window.show()
    sys.exit(app.exec_())