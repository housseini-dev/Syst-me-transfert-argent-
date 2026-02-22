import mysql.connector
from connexion import get_connection   # même fichier db.py que les autres modules

# -----------------------------
# AJOUT AGENCE
# -----------------------------
def ajouter_agence(nom, ville, pays):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO agence (nom_agence, ville_agence, pays_agence)
        VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (nom, ville, pays))
        conn.commit()

        return True

    except Exception as e:
        print("❌ Erreur ajout agence :", e)
        return False

    finally:
        cursor.close()
        conn.close()


# -----------------------------
# LISTE DES AGENCES
# -----------------------------
def chercher_agences():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT id_agence, nom_agence, ville_agence, pays_agence
        FROM agence
        ORDER BY pays_agence, ville_agence
    """)

    agences = cursor.fetchall()

    cursor.close()
    conn.close()

    return agences


# -----------------------------
# SUPPRESSION AGENCE
# -----------------------------
def supprimer_agence(id_agence):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM agence WHERE id_agence = %s",
        (id_agence,)
    )

    conn.commit()

    cursor.close()
    conn.close()
    
def get_nom_agence():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT nom_agence FROM agence LIMIT 1")
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result[0] if result else "AGENCE TRANSFERT"

