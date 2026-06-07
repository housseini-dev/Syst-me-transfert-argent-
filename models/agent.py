import hashlib
from core.database import get_connection


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def ajouter_agent(nom: str, prenom: str, telephone: str, email: str, role: str, password: str) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO agent (nom, prenom, telephone, email, role, password) VALUES (%s, %s, %s, %s, %s, %s)",
            (nom, prenom, telephone, email, role, hash_password(password))
        )
        conn.commit()
        return True
    except Exception as e:
        print(f"Erreur ajouter_agent: {e}")
        return False
    finally:
        cursor.close()
        conn.close()


def verifier_agent(telephone: str, password: str) -> dict | None:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT * FROM agent WHERE telephone = %s AND password = %s",
            (telephone, hash_password(password))
        )
        return cursor.fetchone()
    except Exception as e:
        print(f"Erreur verifier_agent: {e}")
        return None
    finally:
        cursor.close()
        conn.close()


def supprimer_agent(id_agent: int) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM agent WHERE id_agent = %s", (id_agent,))
        conn.commit()
        return True
    except Exception as e:
        print(f"Erreur supprimer_agent: {e}")
        return False
    finally:
        cursor.close()
        conn.close()


def lister_agents() -> list:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT id_agent, nom, prenom, telephone, email, role FROM agent")
        return cursor.fetchall()
    except Exception as e:
        print(f"Erreur lister_agents: {e}")
        return []
    finally:
        cursor.close()
        conn.close()
