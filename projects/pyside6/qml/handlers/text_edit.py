from PySide6.QtCore import QObject, Slot


class TextEditBackend(QObject):
    @Slot()
    def buttonClicked(self):
        print("Кнопка в QML была нажата! Логика выполнена в Python.")
