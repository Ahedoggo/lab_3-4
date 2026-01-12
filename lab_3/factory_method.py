from abc import ABC, abstractmethod

# Продукт - Уведомление
class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

# Конкретные продукты
class EmailNotification(Notification):
    def send(self, message):
        return f"Отправляем email: {message}"

class SMSNotification(Notification):
    def send(self, message):
        return f"Отправляем SMS: {message}"

class PushNotification(Notification):
    def send(self, message):
        return f"Отправляем push: {message}"

# Создатель (Фабрика)
class NotificationFactory(ABC):
    @abstractmethod
    def create_notification(self) -> Notification:
        pass
    
    def notify_user(self, user, message):
        notification = self.create_notification()
        result = notification.send(f"{user}, {message}")
        print(result)

# Конкретные фабрики
class EmailFactory(NotificationFactory):
    def create_notification(self) -> Notification:
        return EmailNotification()

class SMSFactory(NotificationFactory):
    def create_notification(self) -> Notification:
        return SMSNotification()

class PushFactory(NotificationFactory):
    def create_notification(self) -> Notification:
        return PushNotification()