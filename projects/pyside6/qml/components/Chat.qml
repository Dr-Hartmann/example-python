import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Item {
    id: root
    required property var backend

    Connections {
        target: root.backend

        function onResponseReceived(response) {
            chatModel.append({
                text: response,
                isUser: false
            });

            Qt.callLater(function () {
                chatView.positionViewAtEnd();
            });
        }
    }

    ListModel {
        id: chatModel
    }

    ColumnLayout {
        anchors.fill: parent
        spacing: 12

        ListView {
            id: chatView

            Layout.fillWidth: true
            Layout.fillHeight: true

            clip: true
            model: chatModel
            spacing: 5

            delegate: Rectangle {
                id: delegate

                required property string text
                required property bool isUser

                width: ListView.view.width
                height: messageText.implicitHeight + 16

                color: isUser ? "#e3f2fd" : "#f5f5f5"

                Text {
                    id: messageText

                    anchors {
                        left: parent.left
                        right: parent.right
                        top: parent.top
                        margins: 8
                    }

                    text: delegate.text
                    wrapMode: Text.Wrap
                }
            }
        }

        RowLayout {
            Layout.fillWidth: true

            TextField {
                id: inputField

                Layout.fillWidth: true

                placeholderText: "Спросите что-нибудь..."

                onAccepted: root.sendMessage()
            }

            Button {
                text: "Отправить"

                Layout.preferredWidth: 80

                onClicked: root.sendMessage()
            }
        }
    }

    function sendMessage() {
        const message = inputField.text.trim();

        if (!message)
            return;
        chatModel.append({
            text: message,
            isUser: true
        });

        backend.sendMessage(message);
        inputField.clear();

        Qt.callLater(function () {
            chatView.positionViewAtEnd();
        });
    }
}
