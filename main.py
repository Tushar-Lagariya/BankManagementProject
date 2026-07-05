import json
import random
import string
from pathlib import Path


class Bank:
    
    database = 'data.json'
    data = []
    
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No such file exists !")
                
    except Exception as err:
        print(f"An exception occured as {err}")
        
    @staticmethod
    def __update():
        with open(Bank.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
            
    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k = 3)
        nums = random.choices(string.digits, k = 3)
        spchar = random.choices("!@#$%^&*", k = 1)
        id = alpha+nums+spchar
        random.shuffle(id)
        return "".join(id)
    
    def Createaccount(self):
        info = {
            "Name": input("Enter Your Name :"),
            "Age": int(input("Enter Your Age :")),
            "Email": input("Enter Your Email :"),
            "Pin": int(input("Enter Your 4 digits Pin :")),
            "AccNo": Bank.__accountgenerate(),
            "Balance": 0
        }
        if info['Age']<18 or len(str(info['Pin'])) != 4:
            print("You can't create your account ")
        else:
            print("Account has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("!! Note Down Your AccNo !!")
            
            Bank.data.append(info)
            Bank.__update()
            
    def depositmoney(self):
        accnumber = input("Tell Your Acc Number ")
        pin = int(input("Tell Your Pin "))
        userdata = [i for i in Bank.data if i['AccNo'] == accnumber and i['Pin'] == pin]
        
        if userdata == False:
            print("Sorry , No data found !!")
        else:
            amount = int(input("Enter amount to deposit"))
            if amount > 10000 or amount < 0:
                print("Sorry , the amount is too much ! You can deposite below 10000 or above 0")
            else:
                userdata[0]['Balance'] += amount
                Bank.__update()
                print("Amount deposited successfully ")
                
    def withdrawmoney(self):
        accnumber = input("Tell Your Acc Number ")
        pin = int(input("Tell Your Pin "))
        userdata = [i for i in Bank.data if i['AccNo'] == accnumber and i['Pin'] == pin]
        
        if userdata == False:
            print("Sorry , No data found !!")
        else:
            amount = int(input("Enter amount to withdwar"))
            if userdata[0]['Balance'] < amount:
                print("Sorry , You don't have that much money")
            else:
                userdata[0]['Balance'] -= amount
                Bank.__update()
                print("Amount withdrew successfully ")
                
    def showdetails(self):
        accnumber = input("Tell Your Acc Number ")
        pin = int(input("Tell Your Pin "))
        userdata = [i for i in Bank.data if i['AccNo'] == accnumber and i['Pin'] == pin]
        print("Your Information are \n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")
            
            
    def updatedetails(self):
        accnumber = input("Tell Your Acc Number ")
        pin = int(input("Tell Your Pin "))
        userdata = [i for i in Bank.data if i['AccNo'] == accnumber and i['Pin'] == pin]
        
        if userdata == False:
            print("No such user found ")
        else:
            print("You can't change the Age, AccNo and Balance !")
            print("Fill the details for change or leave it empty for no change ")
            
            newdata = {
                "Name" : input("Tell new name or press Enter (to skip) : "),
                "Email" : input("Tell new Email or press Enter (to skip) :"),
                "Pin" : input("Enter new Pin or press Enter (to skip) : ")
            }
            
            if newdata["Name"] == "":
                newdata["Name"] == userdata[0]["Name"]
                
            if newdata["Email"] == "":
                newdata["Email"] == userdata[0]["Email"]
                
            if newdata["Pin"] == "":
                newdata["Pin"] == userdata[0]["Pin"]
                
            newdata['Age'] = userdata[0]['Age']
            newdata['AccNo'] = userdata[0]['AccNo']
            newdata['Balance'] = userdata[0]['Balance']
            
            if type(newdata['Pin']) == str:
                newdata['Pin'] = int(newdata['Pin'])
                
            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]
                    
            Bank.__update()
            print("Details updated successfully ")     
            
    def delete(self):
        accnumber = input("Tell Your Acc Number ")
        pin = int(input("Tell Your Pin "))
        userdata = [i for i in Bank.data if i['AccNo'] == accnumber and i['Pin'] == pin]
        
        if userdata == False:
            print("Sorry no such data exists")
        else:
            check = input("Press y if you actually want to delete the account or press n for not  :")
            if check == "n" or check == "N":
                print("Bypassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("Account deleted sucessfully")
                Bank.__update()
    
user = Bank()

print("Press 1 For Create an Account :")
print("Press 2 For Deposite Money :")
print("Press 3 For Withdraw Money :")
print("Press 4 For Details :")
print("Press 5 For Updating the Details :")
print("Press 6 For Delete Your Account :")

check = int(input("Enter Your Response : "))

if check==1:
    user.Createaccount()
    
if check == 2:
    user.depositmoney()
    
if check == 3:
    user.withdrawmoney()
    
if check == 4:
    user.showdetails()
    
if check == 5:
    user.updatedetails()
    
if check == 6:
    user.delete()