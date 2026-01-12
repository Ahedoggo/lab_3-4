class Car:
    def __init__(self):
        self.model = ""
        self.color = ""
        self.engine = ""
    
    def __str__(self):
        return f"Автомобиль: {self.model}, цвет: {self.color}, двигатель: {self.engine}"

class CarBuilder:
    def __init__(self):
        self.car = Car()
    
    def set_model(self, model):
        self.car.model = model
        return self
    
    def set_color(self, color):
        self.car.color = color
        return self
    
    def set_engine(self, engine):
        self.car.engine = engine
        return self
    
    def build(self):
        return self.car