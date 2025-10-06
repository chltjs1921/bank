from account import SavingAccount, CheckingAccount
from user import BankUser

user1 = BankUser("A", 1000)

user1.deduct_money(200)
account1 = CheckingAccount(user1.get_name(), 200)
user1.add_account(account1)

user1.deduct_money(800)
account2 = SavingAccount(user1.get_name(), 800, 0.05)
user1.add_account(account2)

account2.unlock()

account2.withdraw(400)
user1.add_money(400)

user1.deduct_money(400)
account1.deposit(400)

user1.get_assets()