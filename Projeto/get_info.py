import os
from validators import parse_biological_gender, parse_birthdate, parse_height, parse_name, parse_weight

def get_info():
    patient_info = {}
    os.system('cls' if os.name == 'nt' else 'clear')
    print('CADASTRO DE PACIENTE:')
    patient_info['name'] = get_name()
    patient_info['birthdate'] = get_birthdate()
    patient_info['height'] = get_height()
    patient_info['weight'] = get_weight()
    patient_info['biological_gender'] = get_biological_gender()
    return patient_info

def get_name():
    while True:
        try:
            name = parse_name(input('Insira o nome do paciente: '))
            return name
        except ValueError as e:
            print(e)

def get_birthdate():
    while True:
        try:
            birthdate = parse_birthdate(input("Insira a data de nascimento (DD/MM/AAAA): "))
            return birthdate
        except ValueError as e:
            print(e)

def get_height():
    while True:
        try:
            height = parse_height(input('Insira a altura do paciente (Ex: 1.82): '))
            return height
        except ValueError as e:
            print(e)

def get_weight():
    while True:
        try:
            weight = parse_weight(input('Insira o peso do paciente (Ex: 85.9): '))
            return weight
        except ValueError as e:
            print(e)

def get_biological_gender():
    while True:
        try:
            biological_gender = parse_biological_gender(input('Insira o gênero biológico (M/F): '))
            return biological_gender
        except ValueError as e:
            print(e)
