import mysql.connector
from mysql.connector import Error


def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",          # change si besoin
            password="",          # mot de passe MySQL
            database="agence_transfert",  # nom EXACT de ta base
            port=3306
        )

        if conn.is_connected():
            return conn

    except Error as e:
        print("❌ Erreur de connexion MySQL :", e)
        return None
