class Device:
    def turn_on(self):
        pass
    
    def turn_off(self):
        pass

class TV(Device):
    def turn_on(self):
        return "Телевизор включен"
    
    def turn_off(self):
        return "Телевизор выключен"

class Radio(Device):
    def turn_on(self):
        return "Радио включено"
    
    def turn_off(self):
        return "Радио выключено"

class Remote:
    def __init__(self, device):
        self.device = device
    
    def toggle_power(self):
        pass

class BasicRemote(Remote):
    def toggle_power(self):
        return self.device.turn_on() if hasattr(self, 'is_on') and not self.is_on else self.device.turn_off()

class AdvancedRemote(Remote):
    def toggle_power(self):
        result = self.device.turn_on() if hasattr(self, 'is_on') and not self.is_on else self.device.turn_off()
        return f"Улучшенный пульт: {result}"