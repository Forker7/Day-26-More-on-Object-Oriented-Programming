class up:

    def __init__(self):
        self.str1 = ""

    def get_string(self):
        self.str1 = input("Enter String: ")

    def printing(self):
        print("Result: ",self.str1.upper())

ob = up()

ob.get_string()
ob.printing()