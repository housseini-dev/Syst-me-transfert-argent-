import random
import string
from connexion import get_connection


# ------------------ UTILS ------------------

def generer_code():
    return "".join(random.choices(string.digits, k=8))


# ------------------ TRANSFERT ------------------

def creer_transfert(
    id_expediteur,
    id_destinataire,
    id_agent,
    id_agence,
    id_destination,
    type_envoi,
    frais_inclus,
    montant
):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        code = generer_code()

        # calcul frais : 0.3 %
        frais = round(montant * 0.003, 2) if frais_inclus == 1 else 0
        total = montant + frais

        sql = """
        INSERT INTO transferts (
            code_envoi,
            id_expediteur,
            id_destinataire,
            id_agent,
            id_agence,
            id_destination,
            type_envoi,
            frais_inclus,
            montant,
            frais,
            total,
            montant_retire,
            statut,
            date_envoi
        )
        VALUES (
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s,
            %s, CURDATE()
        )
        """

        cursor.execute(sql, (
            code,
            id_expediteur,
            id_destinataire,
            id_agent,
            id_agence,
            id_destination,
            type_envoi,
            frais_inclus,
            montant,
            frais,
            total,
            0,
            "ENVOYÉ"
        ))

        conn.commit()
        return code

    except Exception as e:
        print("❌ Erreur création transfert :", e)
        return None

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def chercher_transfert_par_code(code):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM transferts WHERE code_envoi = %s",
            (code,)
        )

        return cursor.fetchone()

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# ======================================
# HISTORIQUE DES TRANSFERTS
# ======================================

def historique_transferts():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT t.code_envoi,
               t.montant,
               t.statut,
               t.date_envoi,
               e.nom_expediteur,
               e.prenom_expediteur,
               d.nom_destinataire,
               d.prenom_destinataire,
               dest.pays_destination,
               dest.ville_destination
        FROM transferts t
        JOIN expediteur e ON t.id_expediteur = e.id_expediteur
        JOIN destinataire d ON t.id_destinataire = d.id_destinataire
        JOIN destination dest ON t.id_destination = dest.id_destination
        ORDER BY t.date_envoi DESC
    """)

    resultats = cursor.fetchall()

    cursor.close()
    conn.close()

    return resultats


def liste_transferts_reçus():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    requete = """
        SELECT 
            t.code_envoi,
            t.montant,
            t.frais,
            t.statut,

            e.nom_expediteur,
            e.prenom_expediteur,

            d.nom_destinataire,
            d.prenom_destinataire,

            dest.ville_destination,
            dest.pays_destination,

            a.nom_agence,

            ag.nom_agent,
            ag.prenom_agent

        FROM transferts t
        JOIN expediteur e ON t.id_expediteur = e.id_expediteur
        JOIN destinataire d ON t.id_destinataire = d.id_destinataire
        JOIN destination dest ON t.id_destination = dest.id_destination
        JOIN agence a ON t.id_agence = a.id_agence
        JOIN agent ag ON t.id_agent = ag.id_agent

        ORDER BY t.id_transfert DESC
    """

    cursor.execute(requete)
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data
