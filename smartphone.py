class Smartphone:

    def __init__(self, brand, model, number):
        self.brand = brand
        self.model = model
        self.number = number

    def say_parameters(self):
        print("марка:", self.brand, ", модель:", self.model, ", абонентский номер:", self.number)
