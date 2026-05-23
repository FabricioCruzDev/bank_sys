from abc import ABC, abstractmethod

class Account(ABC):
    '''SUPER CLASS ACCOUNT'''
    def __init__(self, client: Person, agency: int, account_number: int, balance: float):
        self.client = client
        self.agency = agency
        self.account_number = account_number
        self.balance = balance

    @abstractmethod
    def withdraw(self, ammount: float):
        raise NotImplementedError()
    

    def get_balance(self):
        print(f'Saldo da conta {self.account_number} R$ {self.balance} - Total disponível R$ {self.balance}')


    def deposit(self, ammount: fla):
        self.balance += ammount
        print(f'Depósito de R${ammount} realizado com sucesso na conta - {self.account_number}, Favorecido: {self.client.name}')
        return self.get_balance()    


class Current_account(Account):

    '''CONTA CORRENTE HERDA DE CONTA E TEM LIMITE EXTRA
    IMPLEMENTA O MÉTODO WITHDRAW PRÓPRIO, SOBRESCREVE OS MÉTODOS DEPOSIT E GET_BALANCE, CALCULA O LIMITE'''

    def __init__(self, client: Person, agency: int, account_number: int, balance: float, credit_limit = 1000.00):
        super().__init__(client, agency, account_number, balance)
        self.CREDIT_LIMIT = credit_limit
        self.limit = self.balance + self.CREDIT_LIMIT


    def calc_limit(self):
        self.limit = self.balance + self.CREDIT_LIMIT 


    def withdraw(self, ammount: float):
        if ammount <= self.limit:
            self.balance -= ammount
            self.calc_limit()
            print(f'Saque de R${ammount} realizado com sucesso')
            return self.get_balance()
        else:
            print(f'Saque de R${ammount} não realizado. LIMITE INDISPONÍVEL')
            self.get_balance()


    def deposit(self, ammount: float):
        self.balance += ammount
        self.calc_limit()
        print(f'Depósito de R${ammount} realizado com sucesso na conta - {self.account_number}, Favorecido: {self.client.name}')
        return self.get_balance() 


    def get_balance(self):
        print(f'Saldo atual da conta {self.account_number} R$ {self.balance} - Limite de crédito R$ {self.CREDIT_LIMIT} - Total disponível R$ {self.limit}')
    
    
class Savings_account(Account):
    '''CONTA POUPANÇA HERDA DE CONRA
    IMPLEMENTA O MÉTODO WITHDRAW PRÓPRIO'''

    def __init__(self, client: Person, agency: int, account_number: int, balance: float):
        super().__init__(client, agency, account_number, balance)


    def withdraw(self, ammount: float):
        if ammount < self.balance:
            self.balance -= ammount
            print(f'Saque de R${ammount} realizado com sucesso')
            return self.get_balance()
        else:
            print(f'Saque de R${ammount} não realizado. O SALDO DA POUPANÇA DEVE SER MAIOR DO QUE R$ 0.00')
            self.get_balance()
    
