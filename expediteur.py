from connexion import get_connection


def chercher_expediteur_par_telephone(telephone):
    conn = get_connection()
    if not conn:
        return None

    cursor = conn.cursor(dictionary=True)

    sql = """
    SELECT *
    FROM expediteur
    WHERE telephone = %s
    """

    cursor.execute(sql, (telephone,))
    expediteur = cursor.fetchone()
    conn.close()
    return expediteur


def ajouter_expediteur(nom, prenom, telephone, numero_piece):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # Vérifier existence
    cursor.execute(
        "SELECT * FROM expediteur WHERE telephone = %s",
        (telephone,)
    )
    row = cursor.fetchone()

    if row:
        conn.close()
        return row

    # Insertion correcte
    try:
        cursor.execute("""
            INSERT INTO expediteur
            (nom_expediteur, prenom_expediteur, telephone, numero_piece)
            VALUES (%s, %s, %s, %s)
        """, (nom, prenom, telephone, numero_piece))

        conn.commit()

        cursor.execute(
            "SELECT * FROM expediteur WHERE telephone = %s",
            (telephone,)
        )
        row = cursor.fetchone()

        conn.close()
        return row

    except Exception as e:
        conn.rollback()
        conn.close()
        print("❌ Erreur ajout expéditeur :", e)
        return None

        

def get_or_create_expediteur(nom, prenom, telephone, numero_piece):
    """
    🔥 FONCTION CLÉ DU PROJET
    """
    expediteur = chercher_expediteur_par_telephone(telephone)

    if expediteur:
        print("🔎 Expéditeur reconnu automatiquement")
        return expediteur

    print("🆕 Nouvel expéditeur, enregistrement automatique")
    id_expediteur = ajouter_expediteur(nom, prenom, telephone, numero_piece)

    if id_expediteur:
        return chercher_expediteur_par_telephone(telephone)

    return None
