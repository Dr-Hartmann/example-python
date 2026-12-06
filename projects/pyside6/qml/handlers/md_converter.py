from markdown import markdown
from PySide6.QtCore import Property, QObject, Signal, Slot


class MdConverterBackend(QObject):
    """A simple markdown converter"""

    sourceTextChanged = Signal()

    def __init__(self, source_text=""):
        super().__init__()
        self._source_text = source_text

    @Property(str, notify=sourceTextChanged)
    def sourceText(self):
        return self._source_text

    @sourceText.setter
    def sourceText(self, val):
        self._source_text = val
        self.sourceTextChanged.emit()

    @Slot(result=str)
    def mdFormat(self):
        return markdown(self._source_text)
