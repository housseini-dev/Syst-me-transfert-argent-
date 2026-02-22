import hashlib
from connexion import get_connection


# ------------------ UTILS ------------------

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


# ------------------ CRUD AGENT ------------------

def ajouter_agent(nom, prenom, genre, matricule, password):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO agent
        (nom_agent, prenom_agent, genre, matricule, mot_de_passe)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(sql, (
            nom,
            prenom,
            genre,
            matricule,
            hash_password(password)
        ))

        conn.commit()
        return True

    except Exception as e:
        print("❌ Erreur ajout agent :", e)
        return False

    finally:
        cursor.close()
        conn.close()


def verifier_login(matricule, password):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        sql = """
        SELECT * FROM agent
        WHERE matricule = %s AND mot_de_passe = %s
        """

        cursor.execute(sql, (
            matricule,
            hash_password(password)
        ))

        return cursor.fetchone()

    except Exception as e:
        print("❌ Erreur login agent :", e)
        return None

    finally:
        cursor.close()
        conn.close()


def supprimer_agent(id_agent):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM agent WHERE id_agent = %s",
            (id_agent,)
        )

        conn.commit()
        return True

    except Exception as e:
        print("❌ Erreur suppression agent :", e)
        return False

    finally:
        cursor.close()
        conn.close()


def chercher_agent():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM agent")
    agent = cursor.fetchall()

    cursor.close()
    conn.close()
    return agent

def verifier_agent(matricule, mot_de_passe):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        # Nettoyage
        matricule = matricule.strip()
        mot_de_passe = mot_de_passe.strip()

        # On récupère l'agent par matricule seulement
        cursor.execute("SELECT * FROM agent WHERE matricule = %s", (matricule,))
        agent = cursor.fetchone()

        if agent:
            # On hash le mot de passe saisi
            mot_hash = hashlib.sha256(mot_de_passe.encode()).hexdigest()

            # On compare avec celui de la base
            if mot_hash == agent["mot_de_passe"]:
                conn.close()
                return agent

        conn.close()
        return None

    except Exception as e:
        print("Erreur :", e)
        return None
