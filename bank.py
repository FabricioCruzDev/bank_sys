from people import Client, Person
from account import Savings_account, Current_account, Account
import enum

class Transactions(enum.Enum):
    DEPOSITO = 1
    SAQUE = 2
    SALDO = 3


class Bank:
    """
    - CLIENTE É UMA PESSOA
    - BANCO TEM AGENCIAS
    - AGENCIAS TEM CONTAS E CLIENTES
    - CLIENTE TEM CONTAS
    """
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name    
        self.agency = {} #DICIONARIOS COM LISTA DE TUPLAS DE CONTA CLIENTE


    def _create_client(self, person: Person, account) -> tuple:
        '''
        Cria um novo cliente
        Recebe uma pessoa e o número da conta
        retorna uma tupla com o número da conta e cliente 
        '''
        c1 = Client(person.name, person.age, account)
        print(f'Criando o cliente {c1.name} - {c1.account_number}')
        return (c1.account_number, c1.name)


    def create_saving_account(self, person: Person, agency: int, account_number: int, balance: float) -> Savings_account:
       ''''
       Criando uma conta poupança, recebe pessoa, agência, e número de conta.
       Responsável por chamar a função para criar cliente
       Retorna umma nova conta
       '''      
       new_acc = Savings_account(person, agency, account_number, balance)
       new_client = self._create_client(person, new_acc.account_number)
       if new_acc.agency not in self.agency.keys():
            self.agency.update({new_acc.agency: [new_client]})
            print(self.agency)
       else:
           self.agency[agency].append(new_client)

       return new_acc



    def create_current_account(self, person: Person, *args) -> Current_account:
        '''
        Cria uma conta corrente:
        Recebe pessoa, agência, número da conta, e limite de crédito opcional.
        responsável por chamar a função para criar cliente
        Retorna uma nova conta
        '''
        new_acc = Current_account(person, *args)
        new_client = self._create_client(person, new_acc.account_number)
        if new_acc.agency not in self.agency.keys():
            self.agency.update({new_acc.agency: [new_client]})
            print(self.agency)
        else:
           self.agency[new_acc.agency].append(new_client)
           print(self.agency)

        return new_acc


    def check_account(self, agency: Account, account_number: Account, name) -> bool:
        '''
        Verifica se a agencia existe, se possui a conta informada e se pertence ao cliente
        '''
        agency_list = list(self.agency.keys())

        if agency in agency_list:
            dict_acc = dict(self.agency[agency])
            print(dict_acc)
            if account_number in dict_acc.keys():
                print(dict_acc[account_number])
                return dict_acc[account_number] == name
            else:
                print(f'Confira o número da conta e nome do cliente')
                return False
        else:
                print(f'Confira o número da agencia')
                return False


    def check_client(self, client) -> bool:
        '''
        Verifica se o cliente pertence a aquela agencia
        '''
        client_list = [cl[1] for cl in list(self.agency.values())]
        if client in client_list:
            return True
        else:
            print(f'Cliente {client} não encontrado')
            return False


    def transaction(self, transaction_code: int, account: Account, ammount=None):
        '''
        Chama as verificações e solicita a operação (ENUM: 1 - DEPÓSITO, 2 - SAQUE, 3 - SALDO) escolhida.
        '''
        trans_code = Transactions(transaction_code)
        
        if (self.check_account(account.agency, account.account_number, account.client.name)):
            if trans_code.value == 1:
                print(f'Executando {trans_code.name}')
                account.deposit(ammount)
        
            if trans_code.value == 2:
                print(f'Executando {trans_code.name}')
                account.withdraw(ammount)

            if trans_code.value == 3:
                print(f'Executando {trans_code.name}')
                account.get_balance()

        else:
            print('Operação cancelada')
