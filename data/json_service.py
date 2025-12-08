import json
from pathlib import Path
from typing import List, Dict, Any


def load_cars(path: str | None = None) -> List[Dict[str, Any]]:
	"""Načte seznam aut ze souboru JSON.

	Vrací seznam slovníků. Cesta je relativní k pracovnímu adresáři, výchozí
	je 'data/cars.json'.
	"""
	file_path = Path(path or Path(__file__).parent / 'cars.json')
	try:
		with file_path.open(encoding='utf-8') as f:
			data = json.load(f)
		if isinstance(data, dict) and 'cars' in data:
			return data['cars']
		if isinstance(data, list):
			return data
	except Exception:
		return []
	return []

