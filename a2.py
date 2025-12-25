class c:
    def __init__(self):
        self.__mp=70000
        
    def s(self):
        print("SELLING PRICE: {}". format(self.__mp))

    def smp(self,price):
        self.__mp=price

co=c()
co.s()
co.__mp=50000   #not work
co.s()
co.smp(80000)   #work
co.s()