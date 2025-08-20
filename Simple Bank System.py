class Account:
	def __init__(self,owner,balance=0):
		self.owner = owner
		self.balance = balance


	def deposit(self,money):
		
		self.balance += money
		print(f"{self.owner} {money}$ has been deposited to your account ")
		return money


	def withdraw(self,money):
		if self.balance >= money:
			self.balance = self.balance - money
			print(f"{self.owner} {money}$ has been withdrawn from your account ")
			return money
		else:
			print("Not enough balance")


	def transfer(self, amount, target_account):
		if self.balance >= amount:
			withdrawn_money = self.withdraw(amount)
			if withdrawn_money > 0:
				target_account.deposit(withdrawn_money)
				print(f"{amount}$ transferred from {self.owner} to {target_account.owner}")
		else:
			print("Transfer failed: Not enough balance")


	def __str__(self):
		return f"Owner: {self.owner} \nbalance: {self.balance}$"


#test code
acc1 = Account("Fryad",100)
acc1.deposit(1000)
print(acc1)
acc1.withdraw(1100)
print(acc1)
acc1.deposit(5000)
print(acc1)
acc2 = Account("Hama",500)
print(acc2)
acc1.transfer(10000,acc2)
acc1.transfer(1000,acc2)
print(acc1)
print(acc2)