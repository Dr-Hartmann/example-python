import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQml

Item {
    id: root

    required property var backend

    readonly property var texts: ["Hello World", "Hallo Welt", "Hei maailma", "Hola Mundo", "Привет мир"]

    function setText() {
        const index = Math.floor(Math.random() * root.texts.length);
        helloText.text = root.texts[index];
    }

    ColumnLayout {
        anchors.fill: parent
        spacing: 12

        Text {
            id: helloText

            text: root.texts[0]
            font.pointSize: 24
            font.bold: true

            Layout.fillWidth: true
            Layout.topMargin: 4
            horizontalAlignment: Text.AlignHCenter
        }

        TextArea {
            id: edit

            text: "Многострочный ввод"
            wrapMode: TextEdit.Wrap
            textFormat: TextEdit.RichText

            padding: 8

            Layout.fillWidth: true
            Layout.preferredHeight: 120

            background: Rectangle {
                color: "white"
                radius: 4
                border.color: "gray"
                border.width: 1
            }
        }

        Button {
            text: "Установить текст"

            Layout.fillWidth: true
            Layout.maximumWidth: 300
            Layout.alignment: Qt.AlignHCenter

            onClicked: root.setText()
        }

        Button {
            text: "Сообщить о нажатии"

            Layout.fillWidth: true
            Layout.maximumWidth: 300
            Layout.alignment: Qt.AlignHCenter

            onClicked: root.backend.buttonClicked()
        }
    }
}
