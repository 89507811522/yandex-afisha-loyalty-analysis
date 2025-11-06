import sys

def check_environment():
    required_packages = [
        'pandas', 'matplotlib', 'seaborn', 
        'phik', 'sqlalchemy', 'dotenv'
    ]
    
    print("Проверка окружения...")
    print("=" * 40)
    
    all_ok = True
    for package in required_packages:
        try:
            __import__(package)
            print(f"OK {package}")
        except ImportError as e:
            print(f"ERROR {package} - Ошибка: {e}")
            all_ok = False
    
    print(f"Версия Python: {sys.version}")
    
    if all_ok:
        print("Все зависимости установлены! Проект готов к запуску.")
        return True
    else:
        print("Установите отсутствующие зависимости: pip install -r requirements.txt")
        return False

if __name__ == "__main__":
    check_environment()
