class ModernChair:
    def sit(self):
        return "Сижу на современном стуле"

class ModernTable:
    def work(self):
        return "Работаю за современным столом"

class VintageChair:
    def sit(self):
        return "Сижу на старинном стуле"

class VintageTable:
    def work(self):
        return "Работаю за старинным столом"

class FurnitureFactory:
    def create_chair(self):
        pass
    
    def create_table(self):
        pass

class ModernFactory(FurnitureFactory):
    def create_chair(self):
        return ModernChair()
    
    def create_table(self):
        return ModernTable()

class VintageFactory(FurnitureFactory):
    def create_chair(self):
        return VintageChair()
    
    def create_table(self):
        return VintageTable()

# Простой пример использования
def create_room(factory):
    chair = factory.create_chair()
    table = factory.create_table()
    print(chair.sit())
    print(table.work())