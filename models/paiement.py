from datetime import datetime
from core.database import get_connection


def verifier_transfert(
    telephone: str = "",
    nom: str = "",
    prenom: str = "",
    code: str = ""
) -> dict | None:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        base_query = """
            SELECT t.*,
                   CONCAT(e.nom, ' ', e.prenom) AS expediteur,
                   e.telephone AS tel_expediteur,
                   CONCAT(d.nom, ' ', d.prenom) AS destinataire,
                   d.telephone AS tel_destinataire,
                   dest.pays, dest.ville
            FROM transferts t
            JOIN expediteur e ON t.id_expediteur = e.id_expediteur
            JOIN destinataire d ON t.id_destinataire = d.id_destinataire
            JOIN destination dest ON t.id_destination = dest.id_destination
            WHERE t.statut = 'En attente'
        """
        if code:
            cursor.execute(base_query + " AND t.code_envoi = %s", (code,))
        elif telephone:
            cursor.execute(base_query + " AND d.telephone = %s", (telephone,))
        elif nom and prenom:
            cursor.execute(base_query + " AND d.nom = %s AND d.prenom = %s", (nom, prenom))
        else:
            return None
        return cursor.fetchone()
    except Exception as e:
        print(f"Erreur verifier_transfert: {e}")
        return None
    finally:
        cursor.close()
        conn.close()


def effectuer_paiement(id_transfert: int, montant_paye: float) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO paiement (id_transfert, montant_paye, date_paiement, statut_paiement) VALUES (%s, %s, %s, 'Payé')",
            (id_transfert, montant_paye, datetime.now())
        )
        cursor.execute(
            "UPDATE transferts SET statut = 'Payé' WHERE id_transfert = %s",
            (id_transfert,)
        )
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print(f"Erreur effectuer_paiement: {e}")
        return False
    finally:
        cursor.close()
        conn.close()


def historique_paiements() -> list:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """SELECT p.id_paiement, t.code_envoi, p.montant_paye, p.date_paiement, p.statut_paiement
               FROM paiement p
               JOIN transferts t ON p.id_transfert = t.id_transfert
               ORDER BY p.date_paiement DESC"""
        )
        return cursor.fetchall()
    except Exception as e:
        print(f"Erreur historique_paiements: {e}")
        return []
    finally:
        cursor.close()
        conn.close()
