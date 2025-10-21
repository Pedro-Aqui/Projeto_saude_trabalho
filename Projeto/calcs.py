from datetime import date

def calc_age(birthdate):
    today = date.today()
    age = today.year - birthdate.year
    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age -= 1
    return age

def calc_imc(patient_info):
    imc = round(patient_info['weight'] / patient_info['height'] ** 2, 2)
    if imc < 18.5:
        status = 'Baixo Peso'
    elif imc <= 24.9:
        status = 'Normal'
    elif imc <= 29.9:
        status = 'Pré-obeso'
    elif imc <= 34.9:
        status = 'Obesidade I'
    elif imc <= 39.9:
        status = 'Obesidade II'
    else:
        status = 'Obesidade III'
    return {'imc': imc, 'class': status}
