from core.database import get_connection


def chercher_destinataire_par_telephone(telephone: str) -> dict | None:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM destinataire WHERE telephone = %s", (telephone,))
        return cursor.fetchone()
    except Exception as e:
        print(f"Erreur chercher_destinataire_par_telephone: {e}")
        return None
    finally:
        cursor.close()
        conn.close()


def ajouter_destinataire(nom: str, prenom: str, telephone: str, num_piece: str) -> int | None:
    existing = chercher_destinataire_par_telephone(telephone)
    if existing:
        return existing["id_destinataire"]
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO destinataire (nom, prenom, telephone, num_piece) VALUES (%s, %s, %s, %s)",
            (nom, prenom, telephone, num_piece)
        )
        conn.commit()
        return cursor.lastrowid
    except Exception as e:
        print(f"Erreur ajouter_destinataire: {e}")
        return None
    finally:
        cursor.close()
        conn.close()


def chercher_destinataire(id_destinataire: int) -> dict | None:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM destinataire WHERE id_destinataire = %s", (id_destinataire,))
        return cursor.fetchone()
    except Exception as e:
        print(f"Erreur chercher_destinataire: {e}")
        return None
    finally:
        cursor.close()
        conn.close()
