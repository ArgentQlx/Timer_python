import json, os
from data.config import *

class DataManager():
    def __init__(self):
        self.last_time_path = SAVED_LAST_TIME_PATH
        self.hand_time_path = SAVED_HAND_TIME_PATH
    
    def get_last_time(self) -> list:
        try:
            with open(self.last_time_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except Exception as e: 
            print(f'Не удалось получить недавнее время - {e}')
            return []

    def save_last_time(self, data: list) -> bool:
        try:
            with open(self.last_time_path, 'w', encoding='utf-8') as file:
                    json.dump(data, file, ensure_ascii=False, indent=4)
                    return True
        except Exception as e:
            print(f'Не удалось сохранить недавнее время - {e}') 
            return False

    def get_hand_time(self) -> list:
        try:
            with open(self.hand_time_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except Exception as e:
            print(f'Не удалось получить сохрененное вручную время - {e}')
            return []
        
    def save_hand_time(self, data: list) -> bool:
        try:
            with open(self.hand_time_path, 'w', encoding='utf-8') as file:
                    json.dump(data, file, ensure_ascii=False, indent=4)
                    return True
        except Exception as e:
            print(f'не удалось сохранить выставленное время - {e}')
            return False
        
    def get_themes(self) -> list:
        res = []
        for path in os.listdir(os.path.abspath('styles')):
            if path.endswith('.css'): res.append(path.replace('.css', ''))
        return res
