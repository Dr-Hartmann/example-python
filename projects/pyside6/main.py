import os

# import signal
import sys
from pathlib import Path

from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

from qml.handlers.chat import ChatBackend
from qml.handlers.md_converter import MdConverterBackend
from qml.handlers.text_edit import TextEditBackend

QML_DIR = Path("qml")


def main():
    """Initializes and manages the application execution"""
    app = QGuiApplication(sys.argv)
    engine = QQmlApplicationEngine()
    engine.addImportPath(sys.path[0])

    # """Needed to close the app with Ctrl+C"""
    # signal.signal(signal.SIGINT, signal.SIG_DFL)

    # """Needed to get proper KDE style outside of Plasma"""
    # if not os.environ.get("QT_QUICK_CONTROLS_STYLE"):
    #     os.environ["QT_QUICK_CONTROLS_STYLE"] = "org.kde.desktop"

    textEditBackend = TextEditBackend()
    chatBackend = ChatBackend()
    mdConverterBackend = MdConverterBackend()

    engine.rootContext().setContextProperty("textEditBackend", textEditBackend)
    engine.rootContext().setContextProperty("chatBackend", chatBackend)
    engine.rootContext().setContextProperty("mdConverterBackend", mdConverterBackend)

    engine.load(QML_DIR / "MainWindow.qml")

    if not engine.rootObjects():
        sys.exit(-1)
    exit_code = app.exec()
    del engine
    sys.exit(exit_code)


if __name__ == "__main__":
    # ! TODO пути не совпадают, между платформами будет проблема:
    # ! 1) хардкод
    # ! 2) путь в .venv
    os.environ["QML2_IMPORT_PATH"] = "/usr/lib/x86_64-linux-gnu/qt6/qml"
    # os.environ["QML2_IMPORT_PATH"] = QLibraryInfo.path(
    #     QLibraryInfo.LibraryPath.Qml2ImportsPath
    # )

    main()
