from PySide6.QtCore import QObject, Signal, Slot


class ChatBackend(QObject):
    responseReceived = Signal(str)

    @Slot(str)
    def sendMessage(self, message):
        print(self, f"Пользователь написал: {message}")
        # Здесь будет ваша логика запроса к API ChatGPT / DeepSeek
        # Имитируем ответ:
        ai_response = f"Эхо: {message}"
        self.responseReceived.emit(ai_response)
