class Configuration:

    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            # Инициализация конфигурации по умолчанию
            cls._instance.settings = {
                "theme": "dark",
                "language": "ru",
                "debug_mode": False
            }
        return cls._instance
    
    def get_setting(self, key):
        return self.settings.get(key)
    
    def set_setting(self, key, value):
        self.settings[key] = value
    
    def show_settings(self):
        print("Текущие настройки:")
        for key, value in self.settings.items():
            print(f"  {key}: {value}")
