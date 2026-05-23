from abc import ABC, abstractmethod

class  Person(ABC):
    '''SUPER CLASSE PERSON COM GETTER E SETTER'''
    def __init__(self, name: str, age: int):
        self._name = name
        self._age = age

    
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, new_name):
        self._name = new_name

    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, new_age):
        self._age = new_age
  

class Client (Person):
    '''HERDA DA CLASSE PERSON'''
    def __init__(self, name, age, account):
        super().__init__(name, age)
        self.account_number = account














