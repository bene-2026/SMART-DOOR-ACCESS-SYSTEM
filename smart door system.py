class Staff:
    def __init__(self,s_name,access_code):
        self.s_name = s_name
        self.__access_code = access_code
    def access_code(self):
        return self.__access_code
    def access_code(self,new_code):
        if len(new_code) >= 6:
            self.__access_code = new_code
            print("Access code updated successfully")
        else:
            print("Error: Access code must be at least 6 characters long")
    def display_info(self):
        print("Staff Name: ", self.s_name)
        print("Access Code: ",self.access_code)

staff1= Staff("Benedicta Acheampong ", "UMaT123")
staff1.display_info()
print("Current Access Code: ", staff.access_code())
staff1.access_code="Admin2026"
staff1.display_info()
staff1.access_code = "123"