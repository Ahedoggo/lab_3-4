class OldPrinter:
    def print_document(self, text):
        return f"Старый принтер печатает: {text}"

class NewPrinterInterface:
    def print(self, content):
        pass

class PrinterAdapter(NewPrinterInterface):
    def __init__(self, old_printer):
        self.old_printer = old_printer
    
    def print(self, content):
        # Адаптируем новый интерфейс к старому
        return self.old_printer.print_document(content)

class Computer:
    def __init__(self, printer):
        self.printer = printer
    
    def print_document(self, text):
        return self.printer.print(text)