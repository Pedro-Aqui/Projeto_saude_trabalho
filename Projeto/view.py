import os
from get_info import get_info
from database import create_table, add_patient, list_patients, get_patient_by_id, delete_patient

def show_welcome():
    os.system('cls' if os.name == 'nt' else 'clear')
    print('Bem-vindo ao Unesc Saúde')
    create_table()

def show_menu():
    while True:
        print('''\nMENU:
1 - Cadastrar paciente
2 - Listar pacientes
3 - Exibir informações de paciente
4 - Excluir paciente
5 - Sair do aplicativo
''')
        option = input('Insira a opção desejada: ').strip()
        os.system('cls' if os.name == 'nt' else 'clear')

        match option:
            case '1':
                patient_info = get_info()
                if patient_info:
                    add_patient(patient_info)
            case '2':
                list_patients()
            case '3':
                try:
                    patient_id = int(input('Insira o ID do paciente: '))
                    patient = get_patient_by_id(patient_id)
                    if patient:
                        print(f"\n--- INFORMAÇÕES DO PACIENTE ---")
                        print(f"ID: {patient['id']}")
                        print(f"Nome: {patient['name']}")
                        print(f"Nascimento: {patient['birthdate'].strftime('%d/%m/%Y')}")
                        print(f"Altura: {patient['height']:.2f}")
                        print(f"Peso: {patient['weight']:.2f}")
                        print(f"Gênero: {patient['biological_gender']}")
                except ValueError:
                    print("ID inválido.")
            case '4':
                try:
                    patient_id = int(input('Insira o ID do paciente que deseja excluir: '))
                    delete_patient(patient_id)
                except ValueError:
                    print("ID inválido.")
            case '5':
                print('Obrigado por utilizar nosso aplicativo.')
                break
            case _:
                print('Opção inválida.')

        if option != '5':
            input('\nPressione Enter para voltar ao menu...')
            os.system('cls' if os.name == 'nt' else 'clear')
