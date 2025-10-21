from datetime import datetime, timedelta

def parse_name(name):
    value = name.strip().title()
    if not value:
        raise ValueError("Nome não pode estar vazio.")
    return value

def parse_birthdate(birthdate_str):
    TODAY = datetime.now()
    MIN_AGE = 18
    MAX_AGE = 120
    MAX_DATE = TODAY - timedelta(days=MIN_AGE * 365)
    MIN_DATE = TODAY - timedelta(days=MAX_AGE * 365)

    try:
        birthdate = datetime.strptime(birthdate_str.strip(), "%d/%m/%Y")
    except ValueError:
        raise ValueError('Insira uma data válida no formato DD/MM/AAAA.')

    if birthdate > TODAY:
        raise ValueError("A data de nascimento não pode ser no futuro.")

    if not (MIN_DATE <= birthdate <= MAX_DATE):
        raise ValueError("O paciente deve ter idade entre 18 e 120 anos.")
    return birthdate

def parse_height(height):
    MIN_HEIGHT = 0.64
    MAX_HEIGHT = 2.51
    try:
        value = float(height)
    except ValueError:
        raise ValueError('Insira uma altura válida (Ex: 1.82).')
    if not MIN_HEIGHT < value < MAX_HEIGHT:
        raise ValueError('Altura fora dos padrões humanos.')
    return value

def parse_weight(weight):
    MIN_WEIGHT = 20
    MAX_WEIGHT = 500
    try:
        value = float(weight)
    except ValueError:
        raise ValueError('Insira um peso válido (Ex: 85.9).')
    if not MIN_WEIGHT < value < MAX_WEIGHT:
        raise ValueError('Peso fora dos padrões humanos.')
    return value

def parse_biological_gender(biological_gender):
    value = biological_gender.upper().strip()
    if value not in ('M', 'F'):
        raise ValueError('Gênero biológico inválido. Use M ou F.')
    return value
