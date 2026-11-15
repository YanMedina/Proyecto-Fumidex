import os
from dotenv import load_dotenv
import mysql.connector
load_dotenv()

def obtener_conexion():
    try:
        return mysql.connector.connect(host=os.getenv('DB_HOST','localhost'),port=int(os.getenv('DB_PORT','3306')),database=os.getenv('DB_NAME','gestion_servicios'),user=os.getenv('DB_USER','root'),password=os.getenv('DB_PASSWORD',''),autocommit=False)
    except mysql.connector.Error as error:
        raise RuntimeError(f'Error de conexion MySQL: {error}') from error
