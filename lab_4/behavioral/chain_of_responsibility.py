class Handler:
    def __init__(self):
        self.next_handler = None
    
    def set_next(self, handler):
        self.next_handler = handler
        return handler
    
    def handle(self, level, message):
        if self.next_handler:
            return self.next_handler.handle(level, message)
        return None

class InfoHandler(Handler):
    def handle(self, level, message):
        if level == "INFO":
            return f"INFO: {message}"
        return super().handle(level, message)

class WarningHandler(Handler):
    def handle(self, level, message):
        if level == "WARNING":
            return f"WARNING: {message}"
        return super().handle(level, message)

class ErrorHandler(Handler):
    def handle(self, level, message):
        if level == "ERROR":
            return f"ERROR: {message}"
        return super().handle(level, message)

class Logger:
    def __init__(self):
        self.info_handler = InfoHandler()
        self.warning_handler = WarningHandler()
        self.error_handler = ErrorHandler()
        
        # Настраиваем цепочку
        self.info_handler.set_next(self.warning_handler).set_next(self.error_handler)
    
    def log(self, level, message):
        result = self.info_handler.handle(level, message)
        if result:
            print(result)
        else:
            print(f"Неизвестный уровень: {level}")