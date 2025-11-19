# person (obj)
#name (attribute)
#talk (method)
class Person:
    def __init__(self,name):
        self.name=name
    def talk(self):
        print("talk")


name_attribute=Person("BOB smith")
print(name_attribute.name)
name_attribute.talk()