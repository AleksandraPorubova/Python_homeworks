class Address:
    #index = 000000
    #city = "unknown"
    #street = "unknown"
    #house = "unknown"
    #flat = 000

    def __init__(self, index, city, street, house, flat):
        self.index = index
        self.city = city
        self.street = street
        self.house = house
        self.flat = flat
        print("создался адресс")

    #def sayAddress(self):
        #print(self.index, self.city, self.street, self.house, "-", self.flat)

#address1 = Address(111, "fff", "aaa", "rrr", 000)
#address1.sayAddress()