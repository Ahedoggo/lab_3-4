class Database:
    def query(self, sql):
        return f"Выполняем запрос: {sql}"

class DatabaseProxy:
    def __init__(self, database, has_access=True):
        self.database = database
        self.has_access = has_access
    
    def query(self, sql):
        if self.has_access:
            return self.database.query(sql)
        return "Доступ запрещен!"