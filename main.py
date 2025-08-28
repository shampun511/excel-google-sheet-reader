import gspread
import pandas as pd


class TableReader:
    def __init__(self, google_credentials="service_account.json"):
        # Авторизация для Google Sheets
        try:
            self.gc = gspread.service_account(filename=google_credentials)
        except Exception as e:
            print("⚠️ Ошибка авторизации Google:", e)
            self.gc = None

    def read_google_sheet(self, sheet_name, worksheet_index=0):
        """Чтение Google Sheets по названию"""
        if not self.gc:
            raise RuntimeError("Нет подключения к Google API")
        sh = self.gc.open(sheet_name)
        worksheet = sh.get_worksheet(worksheet_index)
        return worksheet.get_all_records()

    def read_excel(self, file_path):
        """Чтение Excel-файла (xls/xlsx)"""
        df = pd.read_excel(file_path)
        return df.to_dict(orient="records")


# ===== Пример использования =====
if __name__ == "__main__":
    reader = TableReader("service_account.json")

    # Пример: читаем Google Таблицу
    try:
        google_data = reader.read_google_sheet("Название вашей таблицы")
        print("Данные из Google Sheets:")
        for row in google_data:
            print(row)
    except Exception as e:
        print("Не удалось прочитать Google Sheets:", e)

    # Пример: читаем Excel
    try:
        excel_data = reader.read_excel("test.xlsx")
        print("\nДанные из Excel:")
        for row in excel_data:
            print(row)
    except Exception as e:
        print("Не удалось прочитать Excel:", e)
