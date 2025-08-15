# shopping_carts.py

class ShoppingCart:
    """
    Класс, представляющий корзину покупок.
    Теперь учитывает покупателя и пользователя, зарегистрировавшего покупку.
    """
    def __init__(self, customer, registered_by):
        """
        :param customer: объект Customer — владелец корзины
        :param registered_by: объект User (часто Admin) — кто зарегистрировал покупку
        """
        self.customer = customer
        self.registered_by = registered_by
        self.items = []

    def add_item(self, product, quantity):
        """
        Добавляет продукт в корзину.
        """
        self.items.append({"Продукт": product, "количество": quantity})

    def remove_item(self, product_name):
        """
        Удаляет продукт из корзины по имени.
        """
        self.items = [item for item in self.items if item["Продукт"].name != product_name]

    def get_total(self):
        """
        Возвращает общую стоимость продуктов в корзине.
        """
        total = sum(item["Продукт"].price * item["количество"] for item in self.items)
        return total

    def get_details(self):
        """
        Возвращает детализированную информацию о покупке:
        - Кто купил
        - Что купил
        - Общая сумма
        - Кто зарегистрировал
        """
        buyer_name = self.customer.username
        registrar_name = self.registered_by.username

        details = f"Покупатель {buyer_name} приобрел:\n"

        if not self.items:
            details += "  (корзина пуста)\n"
        else:
            for item in self.items:
                product = item["Продукт"]
                quantity = item["количество"]
                details += f"  - {product.get_details()}, Количество: {quantity}\n"

        details += f"Общая сумма: {self.get_total()} руб\n"
        details += f"Зарегистрировал покупку пользователь: {registrar_name}"

        return details