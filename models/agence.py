from core.database import get_connection


def ajouter_agence(nom: str, adresse: str, telephone: str) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO agence (nom, adresse, telephone) VALUES (%s, %s, %s)",
            (nom, adresse, telephone)
        )
        conn.commit()
        return True
    except Exception as e:
        print(f"Erreur ajouter_agence: {e}")
        return False
    finally:
        cursor.close()
        conn.close()


def lister_agences() -> list:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM agence")
        return cursor.fetchall()
    except Exception as e:
        print(f"Erreur lister_agences: {e}")
        return []
    finally:
        cursor.close()
        conn.close()


def supprimer_agence(id_agence: int) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM agence WHERE id_agence = %s", (id_agence,))
        conn.commit()
        return True
    except Exception as e:
        print(f"Erreur supprimer_agence: {e}")
        return False
    finally:
        cursor.close()
        conn.close()


def get_nom_agence(id_agence: int) -> str:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT nom FROM agence WHERE id_agence = %s", (id_agence,))
        row = cursor.fetchone()
        return row[0] if row else "Agence Inconnue"
    except Exception as e:
        print(f"Erreur get_nom_agence: {e}")
        return "Agence Inconnue"
    finally:
        cursor.close()
        conn.close()
