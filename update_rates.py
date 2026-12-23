import json
import os
from datetime import datetime
import urllib.request

# Актуальные цены на топливо на Маврикии (в MUR за литр)
FUEL_PRICES_MUR = {
    "petrol": 77.70,  # Бензин (Mogas / Unleaded)
    "diesel": 78.35   # Дизель (Gas Oil)
}

def update_mauritius_data():
    # Бесплатный открытый API курсов валют с базовой валютой MUR
    url = "".join(["https://", "open", ".", "er-api", ".", "com/v6/latest/MUR"])
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))

        rates = data["rates"]

        # Сразу получаем прямые курсы 1 MUR к USD, EUR и GBP
        result = {
            "updated_at": datetime.now().strftime("%Y-%m-%d"),
            "fuel_prices_mur": FUEL_PRICES_MUR,
            "rates": {
                "MUR_to_USD": round(rates["USD"], 4),
                "MUR_to_EUR": round(rates["EUR"], 4),
                "MUR_to_GBP": round(rates["GBP"], 4)
            }
        }

        # Сохраняем файл в папку сайта portlouiscars.site
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, "portlouiscars.site", "mauritius_fuel.json")
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        print("Data updated successfully:", result["updated_at"])

    except Exception as e:
        print("Error updating rates:", e)

if __name__ == "__main__":
    update_mauritius_data()
