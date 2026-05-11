import shutil
import argparse
from pathlib import Path

def copy_files_recursively(src_dir: Path, dest_dir: Path):
    """
    Рекурсивно проходить по директорії src_dir та копіює файли у dest_dir,
    сортуючи їх за розширеннями.
    """
    try:
        if not src_dir.exists() or not src_dir.is_dir():
            print(f"Помилка: Вихідна директорія '{src_dir}' не існує або це не папка.")
            return

        for item in src_dir.iterdir():
            if item.is_dir():
                # Рекурсивний виклик для піддиректорії
                copy_files_recursively(item, dest_dir)
            elif item.is_file():
                # Отримуємо розширення файлу (без крапки). Якщо розширення немає, використовуємо 'unknown'
                ext = item.suffix[1:] if item.suffix else 'unknown'
                target_dir = dest_dir / ext
                
                # Створюємо директорію для розширення, якщо її ще немає
                target_dir.mkdir(parents=True, exist_ok=True)
                
                # Копіюємо файл
                shutil.copy2(item, target_dir / item.name)
                
    except PermissionError as e:
        print(f"Помилка доступу до файлу/директорії: {e}")
    except Exception as e:
        print(f"Виникла непередбачувана помилка: {e}")

def main():
    parser = argparse.ArgumentParser(description="Рекурсивне копіювання та сортування файлів за розширенням.")
    parser.add_argument("src_dir", type=str, help="Шлях до вихідної директорії")
    parser.add_argument("dest_dir", type=str, nargs='?', default="dist", help="Шлях до директорії призначення (за замовчуванням: dist)")
    
    args = parser.parse_args()
    
    src_path = Path(args.src_dir)
    dest_path = Path(args.dest_dir)
    
    print(f"Починаємо сортування файлів з '{src_path}' до '{dest_path}'...")
    copy_files_recursively(src_path, dest_path)
    print("Сортування завершено!")

if __name__ == "__main__":
    main()