import sys
from pathlib import Path

from PySide6 import QtWidgets as qtw

from Application_FakeDataGenerator.UI.ui_fakedatagenerator import Ui_w_FakeDataGenerator


class FakeDataGenerator(qtw.QWidget, Ui_w_FakeDataGenerator):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.spinBox.setRange(1, 5000)
        self.spinBox.setValue(10)
        self.pushButton_3.clicked.connect(self.generate_data)

    def generate_data(self):
        fields = [
            field
            for field, checkbox in (
                ("id", self.checkBox),
                ("first_name", self.checkBox_2),
                ("last_name", self.checkBox_3),
                ("age", self.checkBox_4),
                ("gender", self.checkBox_5),
                ("email", self.checkBox_6),
                ("job", self.checkBox_9),
                ("race", self.checkBox_7),
                ("language", self.checkBox_8),
                ("city", self.checkBox_10),
            )
            if checkbox.isChecked()
        ]

        if not fields:
            qtw.QMessageBox.warning(
                self,
                "No Fields Selected",
                "Select at least one field to generate."
            )
            return

        file_filters = {
            "CSV files (*.csv)": ".csv",
            "Excel files (*.xlsx)": ".xlsx",
            "JSON files (*.json)": ".json",
        }
        file_path, selected_filter = qtw.QFileDialog.getSaveFileName(
            self,
            "Save Generated Data",
            "generated_data",
            ";;".join(file_filters),
            "CSV files (*.csv)"
        )

        if not file_path:
            return

        extension = file_filters.get(selected_filter)
        if extension is None:
            qtw.QMessageBox.warning(
                self,
                "Invalid File Type",
                "Choose CSV, Excel, or JSON as the export format."
            )
            return

        destination = Path(file_path)
        if destination.suffix and destination.suffix.lower() != extension:
            qtw.QMessageBox.warning(
                self,
                "Invalid File Extension",
                f"Choose a filename ending in {extension}."
            )
            return

        file_path = str(destination.with_suffix(extension))

        try:
            from Application_API.fake_data_api import export, generate

            data = generate(fields, self.spinBox.value())
            export(data, file_path)
        except Exception as error:
            qtw.QMessageBox.critical(
                self,
                "Data Generation Failed",
                str(error)
            )
            return

        qtw.QMessageBox.information(
            self,
            "Data Generated",
            f"Generated {len(data)} rows and saved them to:\n{file_path}"
        )


if __name__ == "__main__":
    app = qtw.QApplication(sys.argv)

    window = FakeDataGenerator()
    window.show()

    sys.exit(app.exec())