import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import org.kde.kirigami as Kirigami

import "./components"

Kirigami.ApplicationWindow {
    id: root

    title: "Hello World"
    visible: true

    width: 1500
    height: 400
    minimumWidth: 1500
    minimumHeight: 400

    color: "lightgray"

    ScrollView {
        anchors.fill: parent
        contentWidth: availableWidth

        RowLayout {
            width: parent.width
            spacing: 16

            ColumnLayout {
                Layout.preferredWidth: 450
                Layout.fillHeight: true

                Text {
                    text: "Редактирование текста"
                    font.pointSize: 24
                    font.bold: true

                    Layout.fillWidth: true
                    Layout.topMargin: 4
                    horizontalAlignment: Text.AlignHCenter
                }

                TextEditor {
                    backend: textEditBackend

                    Layout.fillWidth: true
                    Layout.preferredHeight: 300
                }
            }

            ColumnLayout {
                Layout.preferredWidth: 450
                Layout.fillHeight: true

                Text {
                    text: "AI Chat"
                    font.pointSize: 24
                    font.bold: true

                    Layout.fillWidth: true
                    Layout.topMargin: 4
                    horizontalAlignment: Text.AlignHCenter
                }

                Chat {
                    backend: chatBackend

                    Layout.fillWidth: true
                    Layout.preferredHeight: 300
                }
            }

            ColumnLayout {
                Layout.preferredWidth: 450
                Layout.fillHeight: true

                Text {
                    text: qsTr("Simple Markdown viewer")
                    font.pointSize: 24
                    font.bold: true

                    Layout.fillWidth: true
                    Layout.topMargin: 4
                    horizontalAlignment: Text.AlignHCenter
                }

                MdConverter {
                    backend: mdConverterBackend

                    Layout.fillWidth: true
                    Layout.preferredHeight: 300
                }
            }
        }
    }
}
