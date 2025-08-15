#first parent
class Phone :
    def __init__(self):
        self.contact={}
    def add_contact(self,name,number):
        if name in self.contact:
            print(f"{name} has been saved before")
        else :
            self.contact[name]={"number":number}
            print(f"{name} is successfully added")
    def remove_contact(self,name):
        if name in self.contact:
            del self.contact[name]
            print(f"{name} is removed")
        else:
            print(f"{name} is not found")
    def call(self,name):
        if name in self.contact:
            print(f"you are calling {name}")
        else:
            print(f"{name} not found in your contacts")

# second parent
class Camera:
    def __init__(self):
        pass
    def take_pic(self):
        print("The picture was taken successfully")


# child
class Smartphone(Phone, Camera):
    def __init__(self):
        Phone.__init__(self)
        Camera.__init__(self)
    def display_contacts(self):
        print(self.contact)



# object
my_phone = Smartphone()
my_phone.add_contact("mohammed","01584")
my_phone.add_contact("mian","012475")
my_phone.add_contact("nadeen","01198")
my_phone.remove_contact("ali")
my_phone.remove_contact("mian")
my_phone.call("nadeen")
my_phone.call("aliaa")
my_phone.take_pic()
my_phone.display_contacts()