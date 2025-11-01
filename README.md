# Retail Store Manager (KivyMD 2.0.1)

A retail store management interface built with KivyMD 2.0.1, featuring:

- **Top App Bar** with title and logout button
- **Session tracking** with live timer
- **Dashboard stats** (Total Sales, Cost of Goods, Gross Profit, Low Stock Items)
- **Navigation buttons** for different sections (POS, Inventory, Transactions, etc.)
- **Category panel** for filtering products
- **Product display area** showing items with prices and stock levels

## Files

- `main.py` — App entry point with RetailStoreApp class
- `main.kv` — KivyMD layout matching the retail store manager interface
- `requirements.txt` — Dependencies (KivyMD 2.0.1.dev1)

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

## Features demonstrated

- **MDTopAppBar** (KivyMD 2.0.1 syntax)
- **MDCard** for stats and product display
- **MDRaisedButton** for navigation
- **Live session timer** using Kivy Clock
- **Responsive layout** with BoxLayout and sizing

## Notes

- The app uses KivyMD 2.0.1.dev1 (development version) which includes the latest Material Design 3 components
- Session timer starts automatically and updates every second
- Navigation buttons print to console when clicked
- Color scheme matches the provided screenshot (red header, green session bar, etc.)
- Window is sized at 1500x800 for desktop viewing

## Customization

To add more products or categories, edit the KV file and add additional MDCard widgets in the product display area or MDRaisedButton widgets in the categories panel.
