import sys
import pandas as pd
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QFormLayout, QComboBox,
    QDateEdit, QLineEdit, QPushButton, QLabel, QTableWidget, QTableWidgetItem, QSizePolicy
)
from PyQt5.QtCore import QDate
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.pyplot as plt
from PyQt5.QtGui import QDoubleValidator


class FinanceManager(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Finance Manager")
        self.resize(1000, 600)

        self.transactions_df = pd.DataFrame(columns=["date", "amount", "entry_type", "category"])
        self.income_tags = []
        self.expense_tags = []

        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout()

        # Form layout
        form = QFormLayout()
        self.date_field = QDateEdit(calendarPopup=True)
        self.date_field.setDate(QDate.currentDate())

       
        self.amount_field = QLineEdit()
        self.amount_field.setValidator(QDoubleValidator(0.0, 1e9, 2))

        self.entry_type_menu = QComboBox()
        self.entry_type_menu.addItems(["Income", "Expense"])
        self.entry_type_menu.currentTextChanged.connect(self.load_category_options)

        self.category_input = QComboBox()
        self.category_input.setEditable(True)
        self.load_category_options("Income")

        self.add_btn = QPushButton("Add Entry")
        self.add_btn.clicked.connect(self.save_transaction)

        form.addRow("Date:", self.date_field)
        form.addRow("Amount:", self.amount_field)
        form.addRow("Type:", self.entry_type_menu)
        form.addRow("Category:", self.category_input)
        form.addRow(self.add_btn)
        main_layout.addLayout(form)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Date", "Amount", "Type", "Category"])
        self.table.setMinimumWidth(900)
        self.table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        table_header = self.table.horizontalHeader()
        table_header.setStretchLastSection(True)
        for i in range(4):
            table_header.setSectionResizeMode(i, table_header.Stretch)

        label = QLabel("<b>All Transactions</b>")
        label.setStyleSheet("padding: 5px;")
        self.table.setCornerWidget(label)
        main_layout.addWidget(self.table)

        # Chart Canvas
        self.chart_canvas = FigureCanvas(plt.figure(figsize=(10, 5)))
        main_layout.addWidget(self.chart_canvas)

        self.setLayout(main_layout)

    def load_category_options(self, selected_type):
        self.category_input.clear()
        categories = self.income_tags if selected_type == "Income" else self.expense_tags
        self.category_input.addItems(sorted(set(categories)))
        self.category_input.setCurrentText("")

    def save_transaction(self):
        entry_date = self.date_field.date().toPyDate()
        try:
            entry_amount = float(self.amount_field.text())
        except ValueError:
            print("Note: Please enter a valid amount.")
            return

        entry_type = self.entry_type_menu.currentText().strip().capitalize()
        category = self.category_input.currentText().strip()

        if not category:
            print("Note: Category is empty. Please provide one.")
            return

        if entry_type == "Income" and category not in self.income_tags:
            self.income_tags.append(category)
        elif entry_type == "Expense" and category not in self.expense_tags:
            self.expense_tags.append(category)

        new_entry = {
            "date": pd.to_datetime(entry_date),
            "amount": entry_amount,
            "entry_type": entry_type,
            "category": category
        }

        self.transactions_df = pd.concat([self.transactions_df, pd.DataFrame([new_entry])], ignore_index=True)

        self.amount_field.clear()
        self.load_category_options(entry_type)
        self.refresh_table()
        self.refresh_charts()

    def refresh_table(self):
        self.transactions_df["entry_type"] = self.transactions_df["entry_type"].str.strip().str.capitalize()
        sorted_data = self.transactions_df.sort_values(by="date", ascending=False)
        self.table.setRowCount(len(sorted_data))

        for row_num, row_data in sorted_data.iterrows():
            self.table.setItem(row_num, 0, QTableWidgetItem(str(row_data["date"].date())))
            self.table.setItem(row_num, 1, QTableWidgetItem(f"{row_data['amount']:.2f}"))
            self.table.setItem(row_num, 2, QTableWidgetItem(row_data["entry_type"]))
            self.table.setItem(row_num, 3, QTableWidgetItem(row_data["category"]))

    def refresh_charts(self):
        self.chart_canvas.figure.clf()
        if self.transactions_df.empty:
            self.chart_canvas.draw()
            return

        df = self.transactions_df.copy()
        df["month"] = df["date"].dt.to_period("M")

        chart1 = self.chart_canvas.figure.add_subplot(131)
        chart2 = self.chart_canvas.figure.add_subplot(132)
        chart3 = self.chart_canvas.figure.add_subplot(133)

        expense_df = df[df["entry_type"] == "Expense"]
        if not expense_df.empty:
            top_spends = expense_df.groupby("category")["amount"].sum().sort_values(ascending=False).head(5)
            top_spends.plot(kind="barh", ax=chart1, title="Top Expenses")

        income_df = df[df["entry_type"] == "Income"]
        if not income_df.empty:
            income_pie = income_df.groupby("category")["amount"].sum()
            # income_pie.plot(kind="pie", ax=chart2, title="Income Share")
            income_pie.plot(kind="pie", ax=chart2, title="Income Share", autopct='%1.1f%%')

        monthly_summary = df.groupby(["month", "entry_type"])["amount"].sum().unstack().fillna(0)
        monthly_summary.plot(kind="bar", ax=chart3, title="Monthly Summary")

        self.chart_canvas.draw()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FinanceManager()
    window.show()
    sys.exit(app.exec_())
