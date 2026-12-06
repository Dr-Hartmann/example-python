import QtQuick
import QtQuick.Layouts
import QtQuick.Controls as Controls

// import org.kde.kirigami as Kirigami

Item {
    id: root

    required property var backend

    ColumnLayout {
        anchors.fill: parent
        spacing: 12

        Controls.TextArea {
            id: sourceArea

            placeholderText: qsTr("Write some Markdown code here")
            wrapMode: Text.WrapAnywhere

            Layout.fillWidth: true
            Layout.fillHeight: true
            // Layout.minimumHeight: Kirigami.Units.gridUnit * 5
        }

        RowLayout {
            Layout.fillWidth: true

            Controls.Button {
                text: qsTr("Format")

                onClicked: {
                    formattedText.text = root.backend.mdFormat();
                }
            }

            Controls.Button {
                text: qsTr("Clear")

                onClicked: {
                    sourceArea.text = "";
                    formattedText.text = "";
                }
            }
        }

        Controls.Label {
            id: formattedText

            textFormat: Text.RichText
            wrapMode: Text.WordWrap

            Layout.fillWidth: true
            Layout.fillHeight: true
            // Layout.minimumHeight: Kirigami.Units.gridUnit * 5
        }
    }
}
