class User:

    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
    
    def say_first_name(self):
        print("имя:", self.first_name)

    def say_last_name(self):
        print("фамилия:", self.last_name)

    def say_first_and_last_name(self):
        print("имя и фамилия:", self.first_name, self.last_name)

    
    