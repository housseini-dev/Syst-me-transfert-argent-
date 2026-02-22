from connexion import get_connection
from datetime import datetime


# 🔎 Vérifier un transfert pour paiement
def verifier_transfert(telephone=None, nom=None, prenom=None, code_envoi=None):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    requete = """
        SELECT t.*,
        a.nom_agence,
        e.nom_expediteur,
        e.prenom_expediteur,
        d.nom_destinataire,
        d.prenom_destinataire,
        dest.ville_destination,
        dest.pays_destination
        FROM transferts t
        join agence a on t.id_agence = a.id_agence
        join expediteur e ON t.id_expediteur = e.id_expediteur
        join destinataire d ON t.id_destinataire =d.id_destinataire
        join destination dest ON t.id_destination = dest.id_destination
        WHERE 1=1
    """

    params = []

    if code_envoi:
        requete += " AND t.code_envoi = %s"
        params.append(code_envoi)

    elif telephone:
        requete += " AND d.telephone = %s"
        params.append(telephone)

    elif nom and prenom:
        requete += " AND d.nom_destinataire = %s AND d.prenom_destinataire = %s"
        params.extend([nom, prenom])

    cursor.execute(requete, tuple(params))
    resultat = cursor.fetchone()

    cursor.close()
    conn.close()

    return resultat


# 💰 Effectuer le paiement
def effectuer_paiement(id_transfert, mode_paiement):

    try:
        conn = get_connection()
        cursor = conn.cursor()

        # 1️⃣ Inserer paiement
        cursor.execute("""
            INSERT INTO paiement
            (id_transfert, mode_paiement, statut_paiement, date_paiement)
            VALUES (%s, %s, %s, NOW())
        """, (id_transfert, mode_paiement, "Payé"))

        # 2️⃣ Mettre à jour transfert
        cursor.execute("""
            UPDATE transferts
            SET statut = 'Payé'
            WHERE id_transfert = %s
        """, (id_transfert,))

        conn.commit()

        cursor.close()
        conn.close()

        return True

    except Exception as e:
        print("❌ Erreur paiement :", e)
        return False

# ================================
# HISTORIQUE DES PAIEMENTS
# ================================

def historique_paiements():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT p.id_paiement,
               p.mode_paiement,
               p.statut_paiement,
               p.date_paiement,
               montant_paye,
               t.code_envoi
        FROM paiement p
        JOIN transferts t ON p.id_transfert = t.id_transfert
        ORDER BY p.date_paiement DESC
    """)

    resultats = cursor.fetchall()

    cursor.close()
    conn.close()

    return resultats
