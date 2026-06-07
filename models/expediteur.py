from core.database import get_connection


def chercher_expediteur_par_telephone(telephone: str) -> dict | None:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM expediteur WHERE telephone = %s", (telephone,))
        return cursor.fetchone()
    except Exception as e:
        print(f"Erreur chercher_expediteur_par_telephone: {e}")
        return None
    finally:
        cursor.close()
        conn.close()


def ajouter_expediteur(nom: str, prenom: str, telephone: str, num_piece: str) -> int | None:
    existing = chercher_expediteur_par_telephone(telephone)
    if existing:
        return existing["id_expediteur"]
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO expediteur (nom, prenom, telephone, num_piece) VALUES (%s, %s, %s, %s)",
            (nom, prenom, telephone, num_piece)
        )
        conn.commit()
        return cursor.lastrowid
    except Exception as e:
        print(f"Erreur ajouter_expediteur: {e}")
        return None
    finally:
        cursor.close()
        conn.close()
