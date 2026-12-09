class Account:
    att=100
    def __init__(self,balance):
        self.d=balance

    def withdrawl(self,ammount):
        if ammount <= self.d:    
            print(f"withdrew ${ammount}")
            self.d-=ammount
        else:
            print("Not sufficient ammount")
    def deposit(self,ammount):
        self.d+=ammount
        print(f"Updated balance is: ${self.d}")

    def display(self):
        print(self.d)

sbi=Account(1000)
sbi.att=100
sbi.display()
sbi.withdrawl(1500)
sbi.display()
sbi.deposit(2000)
sbi.display()
sbi.withdrawl(1400)
sbi.display()