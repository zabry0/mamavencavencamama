import tkinter as tk
from tkinter import ttk
from typing import Callable, List, Any


class CarTable(ttk.Frame):
    """
    Třída reprezentující tabulku automobilů.
    
    Tato komponenta zobrazuje seznam automobilů v tabulkovém formátu
    pomocí widgetu Treeview. Umožňuje výběr řádku pro editaci nebo smazání.
    
    Dědí od ttk.Frame, což umožňuje snadné vložení do jakéhokoli okna.
    
    Atributy:
        tree (ttk.Treeview): Widget pro zobrazení tabulky
        scrollbar (ttk.Scrollbar): Posuvník pro tabulku
        on_select (Callable): Callback při výběru řádku
    """
    
    COLUMNS = ('id', 'brand', 'model', 'year', 'price', 'color', 'mileage')
    COLUMN_NAMES = {
        'id': 'ID',
        'brand': 'Značka',
        'model': 'Model',
        'year': 'Rok',
        'price': 'Cena (Kč)',
        'color': 'Barva',
        'mileage': 'Najeto (km)'
    }
    COLUMN_WIDTHS = {
        'id': 50,
        'brand': 100,
        'model': 100,
        'year': 70,
        'price': 100,
        'color': 100,
        'mileage': 100
    }
    
    def __init__(self, parent, on_select: Callable = None):
        """
        Inicializace tabulky automobilů.
        
        Args:
            parent: Rodičovský widget
            on_select: Callback funkce volaná při výběru řádku
        """
        super().__init__(parent)
        
        self.on_select = on_select
        self._create_widgets()
        self._configure_columns()
        self._bind_events()
    
    def _create_widgets(self):
        """
        Vytvoří a rozmístí widgety tabulky.
        """
        style = ttk.Style()
        style.configure("Treeview", rowheight=30, font=('Segoe UI', 10))
        style.configure("Treeview.Heading", font=('Segoe UI', 10, 'bold'))
        
        self.tree = ttk.Treeview(
            self,
            columns=self.COLUMNS,
            show='headings',
            selectmode='browse'
        )
        
        self.scrollbar = ttk.Scrollbar(
            self,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def _configure_columns(self):
        """
        Nastaví parametry sloupců tabulky.
        """
        for col in self.COLUMNS:
            self.tree.heading(col, text=self.COLUMN_NAMES[col])
            self.tree.column(
                col,
                width=self.COLUMN_WIDTHS[col],
                anchor=tk.CENTER if col in ('id', 'year') else tk.W
            )
    
    def _bind_events(self):
        """
        Naváže události na widgety.
        """
        self.tree.bind('<<TreeviewSelect>>', self._on_row_select)
    
    def _on_row_select(self, event):
        """
        Handler pro výběr řádku v tabulce.
        
        Args:
            event: Událost výběru
        """
        if self.on_select:
            selected = self.get_selected_car_id()
            if selected is not None:
                self.on_select(selected)
    
    def refresh(self, cars: List[Any]):
        """
        Obnoví data v tabulce.
        
        Args:
            cars: Seznam objektů s atributy (id, brand, model, year, price, color, mileage)
        """
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for car in cars:
            # support both objects with attributes and dicts
            def get(key, default=None):
                if isinstance(car, dict):
                    return car.get(key, default)
                return getattr(car, key, default)

            price = get('price') or 0
            mileage = get('mileage') or 0

            values = (
                get('id'),
                get('brand'),
                get('model'),
                get('year'),
                f"{price:,.0f}".replace(',', ' '),
                get('color'),
                f"{mileage:,}".replace(',', ' ')
            )
            self.tree.insert('', tk.END, values=values, iid=str(get('id')))
    
    def get_selected_car_id(self) -> int:
        """
        Vrátí ID vybraného automobilu.
        
        Returns:
            int: ID vybraného automobilu nebo None
        """
        selection = self.tree.selection()
        if selection:
            return int(selection[0])
        return None
    
    def clear_selection(self):
        """
        Zruší výběr v tabulce.
        """
        self.tree.selection_remove(self.tree.selection())
    
        