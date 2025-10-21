import sqlite3
from datetime import datetime

DB_NAME = "unesc_saude.db"

def connect():
    return sqlite3.connect(DB_NAME)

def create_table():
    try:
        with connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS patients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    birthdate TEXT NOT NULL,
                    height REAL NOT NULL,
                    weight REAL NOT NULL,
                    biological_gender TEXT NOT NULL
                );
            """)
            conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao criar tabela: {e}")

def add_patient(patient_info):
    try:
        with connect() as conn:
            conn.execute("""
                INSERT INTO patients (name, birthdate, height, weight, biological_gender)
                VALUES (?, ?, ?, ?, ?);
            """, (
                patient_info['name'].strip().title(),
                patient_info['birthdate'].isoformat(),
                float(patient_info['height']),
                float(patient_info['weight']),
                patient_info['biological_gender'].upper()
            ))
            conn.commit()
            print("Paciente cadastrado com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao inserir paciente: {e}")

def list_patients():
    try:
        with connect() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, birthdate, height, weight, biological_gender FROM patients;")
            rows = cursor.fetchall()
            if not rows:
                print("Nenhum paciente cadastrado.")
                return
            for p in rows:
                print(f"ID: {p[0]} | Nome: {p[1]} | Nascimento: {datetime.fromisoformat(p[2]).strftime('%d/%m/%Y')} | Altura: {p[3]:.2f} | Peso: {p[4]:.2f} | Gênero: {p[5]}")
    except sqlite3.Error as e:
        print(f"Erro ao listar pacientes: {e}")

def get_patient_by_id(patient_id):
    try:
        with connect() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM patients WHERE id = ?;", (patient_id,))
            r = cursor.fetchone()
            if r:
                return {'id': r[0], 'name': r[1], 'birthdate': datetime.fromisoformat(r[2]), 'height': r[3], 'weight': r[4], 'biological_gender': r[5]}
            print("Paciente não encontrado.")
    except sqlite3.Error as e:
        print(f"Erro ao buscar paciente: {e}")

def delete_patient(patient_id):
    try:
        with connect() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM patients WHERE id = ?;", (patient_id,))
            conn.commit()
            if cursor.rowcount == 0:
                print("Paciente não encontrado para exclusão.")
            else:
                print("Paciente excluído com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao excluir paciente: {e}")

if __name__ == "__main__":
    create_table()
