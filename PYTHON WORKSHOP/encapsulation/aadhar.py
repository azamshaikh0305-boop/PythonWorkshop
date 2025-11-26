from sys import dont_write_bytecode


class Aadhar:

    def __init__(self,name,aadhar_number,dob,finger_print,retina):
        self.name=name
        self.aadhar_number=aadhar_number
        self.dob=dob
        self._finger_print=finger_print
        self.__retina=retina

    def display_userData(self):
        print(self.name)
        print(self.aadhar_number)
        print(self.dob)
        print(self._finger_print)
        print(self.__retina)

    def getRetina(self):
        return self.__retina

var=Aadhar("Azam",65743920,"1-jan-2003","jhfksh","jytu")
var.display_userData()
var.getRetina()






