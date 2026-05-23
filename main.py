from people import Person
from bank import Bank


DEPOSITO  = 1
SAQUE = 2
SALDO = 3

b1 = Bank(1, 'acme')
b2 = Bank(2, 'tabajara')

pessoa = Person('Fabricio', 42)
p2 = Person('Josi', 38)

conta_poupanca1 = b1.create_saving_account(pessoa, 200, 0, 200.00)
conta_corrente1 = b1.create_current_account(pessoa, 200, 11, 1500.00)
conta_corrente2 = b1.create_current_account(p2, 200, 12, 5000.00)
conta_poupanca2 = b1.create_saving_account(p2, 100, 55, 100)






b1.transaction(DEPOSITO, conta_corrente1, 200)
print()
b1.transaction(SAQUE, conta_corrente1, 50.20)
print()
b1.transaction(SALDO, conta_corrente1)
print()
b1.transaction(SAQUE, conta_corrente1, 2349.8)
print()
b2.transaction(SAQUE, conta_corrente1, 2349.8)







