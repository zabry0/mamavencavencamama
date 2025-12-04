import tkinter as tk
from tkinter import ttk
from ui.car_table import CarTable

class MainWindow:
    # Hlavní okno aplikace
    def __init__(self, root):
        self.root = root
        self.configure_window()
        self._create_widgets()

    def configure_window(self):
        self.root.title("Správa automobilů")
        self.root.geometry("800x600")
        self.root.minsize(600, 400)

    def _create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Nadpis
        title = ttk.Label(
            main_frame,
            text="Správa automobilů",
            font=("Arial", 16)
        )
        title.pack(pady=(0, 24))

        # Tabulka automobilů
        table_frame = ttk.Frame(main_frame)
        table_frame.pack(fill=tk.BOTH, expand=True)

        # If CarTable is a custom widget:
        self.car_table = CarTable(table_frame)
        self.car_table.pack(fill=tk.BOTH, expand=True)

    def run(self):
        self.root.mainloop()