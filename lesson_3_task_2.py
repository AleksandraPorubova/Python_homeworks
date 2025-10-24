from smartphone import Smartphone
catalog = [
    Smartphone("Apple", "iPhone SE", "+79996663322"),
    Smartphone("Xiaomi", "Redmi A2", "+79118774545"),
    Smartphone("Samsung", "Galaxy S20", "+79656656565"),
    Smartphone("Xiaomi", "Redmi Note 8", "+79117778787"),
    Smartphone("Apple", "iPhone 15", "+78887778787")]


for phone in catalog:
    phone.say_parameters()
