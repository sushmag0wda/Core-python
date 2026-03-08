'''
Types of Methods in Python

-Methods can be classified based on:
-Whether they accept parameters
-Whether they return a value

We’ll use an ATM analogy for better understanding.


✅ 1. No Parameter & No Return Value

Takes no input

Returns nothing

📌 Example: Checking ATM system status

class ATM:

    def check_status(self):
        print("ATM is working properly")


atm1 = ATM()
atm1.check_status()

✔ No input
✔ No return value

✅ 2. No Parameter & Return Value

Takes no input

Returns some value

📌 Example: Getting account balance

class ATM:

    def get_balance(self):
        return 5000


atm1 = ATM()
balance = atm1.get_balance()
print("Balance:", balance)

✔ No input
✔ Returns data

✅ 3. Accept Parameter & No Return Value

Takes input

Does not return anything

📌 Example: Sending SMS notification

class ATM:

    def send_sms(self, mobile_number):
        print("SMS sent to", mobile_number)


atm1 = ATM()
atm1.send_sms(9876543210)

✔ Accepts parameter
✔ No return

✅ 4. Accept Parameter & Return Value

Takes input

Returns result

📌 Example: Withdraw money

class ATM:

    def withdraw(self, amount):
        balance = 5000
        if amount <= balance:
            return "Please collect your cash"
        else:
            return "Insufficient balance"


atm1 = ATM()
print(atm1.withdraw(2000))

✔ Accepts input
✔ Returns output

'''