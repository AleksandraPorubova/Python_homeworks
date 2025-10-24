from address import Address
from mailing import Mailing

to_address = Address(987987, "Moscow", "Lenina", "31A", 5)
from_address = Address(123123, "Saint Petersburg", "Kazanskaya", "12", 2)

mailing_1 = Mailing(to_address, from_address, 500, "ab001200")

print("Отправление", mailing_1.track, "из", mailing_1.from_address.index, mailing_1.from_address.city, mailing_1.from_address.street, mailing_1.from_address.house, "-", mailing_1.from_address.flat, "в", mailing_1.to_address.index, mailing_1.to_address.city, mailing_1.to_address.street, mailing_1.to_address.house, "-", mailing_1.to_address.flat, ". Стоимость", mailing_1.cost, "рублей.")

print(f"Отправление {mailing_1.track} из {mailing_1.from_address.index}, {mailing_1.from_address.city}, {mailing_1.from_address.street}, {mailing_1.from_address.house} - {mailing_1.from_address.flat} в {mailing_1.to_address.index}, {mailing_1.to_address.city}, {mailing_1.to_address.street}, {mailing_1.to_address.house} - {mailing_1.to_address.flat}. Стоимость {mailing_1.cost} рублей.")
