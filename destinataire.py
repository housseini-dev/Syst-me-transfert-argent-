from connexion import get_connection


def ajouter_destinataire(nom, prenom, telephone, numero_piece):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # 1️⃣ Chercher s’il existe déjà
    cursor.execute(
        "SELECT * FROM destinataire WHERE telephone = %s",
        (telephone,)
    )
    dest = cursor.fetchone()

    if dest:
        return dest  # ✅ déjà existant

    # 2️⃣ Sinon on l’insère
    cursor.execute("""
        INSERT INTO destinataire
        (nom_destinataire, prenom_destinataire, telephone, numero_piece)
        VALUES (%s, %s, %s, %s)
    """, (nom, prenom, telephone, numero_piece))

    conn.commit()

    return {
        "id_destinataire": cursor.lastrowid,
        "nom_destinataire": nom,
        "prenom_destinataire": prenom,
        "telephone": telephone
    }


def chercher_destinataire(id_destinataire):
    conn = get_connection()
    if not conn:
        return None

    cursor = conn.cursor(dictionary=True)

    sql = """
    SELECT *
    FROM destinataire
    WHERE id_destinataire = %s
    """

    cursor.execute(sql, (id_destinataire,))
    destinataire = cursor.fetchone()
    conn.close()
    return destinataire
