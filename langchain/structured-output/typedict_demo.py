import string
from typing import TypedDict

class Person(TypedDict):
    name: string;
    age: int;

person_one: Person = {'name': 'Aayush', 'age': 35};
print(person_one)