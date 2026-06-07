import random
from datetime import datetime
from core.database import get_connection
from config import TAUX_FRAIS


def generer_code() -> str:
    return str(random.randint(10000000, 99999999))


def creer_transfert(
    id_expediteur: int,
    id_destinataire: int,
    id_destination: int,
    id_agent: int,
    id_agence: int,
    montant: float,
    type_transfert: str,
    frais_inclus: bool = False
) -> str | None:
    code = generer_code()
    frais = round(montant * TAUX_FRAIS, 2)
    montant_net = round(montant - frais, 2) if frais_inclus else montant
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """INSERT INTO transferts
               (code_envoi, id_expediteur, id_destinataire, id_destination,
                id_agent, id_agence, montant, frais, type_transfert, statut, date_transfert)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 'En attente', %s)""",
            (code, id_expediteur, id_destinataire, id_destination,
             id_agent, id_agence, montant_net, frais, type_transfert, datetime.now())
        )
        conn.commit()
        return code
    except Exception as e:
        print(f"Erreur creer_transfert: {e}")
        return None
    finally:
        cursor.close()
        conn.close()


def chercher_transfert_par_code(code: str) -> dict | None:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(
            """SELECT t.*,
                      CONCAT(e.nom, ' ', e.prenom) AS expediteur,
                      e.telephone AS tel_expediteur,
                      CONCAT(d.nom, ' ', d.prenom) AS destinataire,
                      d.telephone AS tel_destinataire,
                      dest.pays, dest.ville
               FROM transferts t
               JOIN expediteur e ON t.id_expediteur = e.id_expediteur
               JOIN destinataire d ON t.id_destinataire = d.id_destinataire
               JOIN destination dest ON t.id_destination = dest.id_destination
               WHERE t.code_envoi = %s""",
            (code,)
        )
        return cursor.fetchone()
    except Exception as e:
        print(f"Erreur chercher_transfert_par_code: {e}")
        return None
    finally:
        cursor.close()
        conn.close()


def historique_transferts() -> list:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """SELECT t.code_envoi,
                      CONCAT(e.nom, ' ', e.prenom) AS expediteur,
                      CONCAT(d.nom, ' ', d.prenom) AS destinataire,
                      dest.pays, dest.ville,
                      t.montant, t.date_transfert, t.statut
               FROM transferts t
               JOIN expediteur e ON t.id_expediteur = e.id_expediteur
               JOIN destinataire d ON t.id_destinataire = d.id_destinataire
               JOIN destination dest ON t.id_destination = dest.id_destination
               ORDER BY t.date_transfert DESC"""
        )
        return cursor.fetchall()
    except Exception as e:
        print(f"Erreur historique_transferts: {e}")
        return []
    finally:
        cursor.close()
        conn.close()


def lister_transferts_pour_recus() -> list:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(
            """SELECT t.*,
                      CONCAT(e.nom, ' ', e.prenom) AS expediteur,
                      e.telephone AS tel_expediteur,
                      CONCAT(d.nom, ' ', d.prenom) AS destinataire,
                      d.telephone AS tel_destinataire,
                      dest.pays, dest.ville
               FROM transferts t
               JOIN expediteur e ON t.id_expediteur = e.id_expediteur
               JOIN destinataire d ON t.id_destinataire = d.id_destinataire
               JOIN destination dest ON t.id_destination = dest.id_destination
               ORDER BY t.date_transfert DESC"""
        )
        return cursor.fetchall()
    except Exception as e:
        print(f"Erreur lister_transferts_pour_recus: {e}")
        return []
    finally:
        cursor.close()
        conn.close()
