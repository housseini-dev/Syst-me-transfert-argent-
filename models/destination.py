from core.database import get_connection


def ajouter_destination(pays: str, ville: str) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO destination (pays, ville) VALUES (%s, %s)",
            (pays, ville)
        )
        conn.commit()
        return True
    except Exception as e:
        print(f"Erreur ajouter_destination: {e}")
        return False
    finally:
        cursor.close()
        conn.close()


def lister_destinations() -> list:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM destination ORDER BY pays, ville")
        return cursor.fetchall()
    except Exception as e:
        print(f"Erreur lister_destinations: {e}")
        return []
    finally:
        cursor.close()
        conn.close()


def lister_pays() -> list[str]:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT DISTINCT pays FROM destination ORDER BY pays")
        return [row[0] for row in cursor.fetchall()]
    except Exception as e:
        print(f"Erreur lister_pays: {e}")
        return []
    finally:
        cursor.close()
        conn.close()


def lister_villes_par_pays(pays: str) -> list[str]:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT ville FROM destination WHERE pays = %s ORDER BY ville", (pays,))
        return [row[0] for row in cursor.fetchall()]
    except Exception as e:
        print(f"Erreur lister_villes_par_pays: {e}")
        return []
    finally:
        cursor.close()
        conn.close()


def get_id_destination(pays: str, ville: str) -> int | None:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT id_destination FROM destination WHERE pays = %s AND ville = %s",
            (pays, ville)
        )
        row = cursor.fetchone()
        return row[0] if row else None
    except Exception as e:
        print(f"Erreur get_id_destination: {e}")
        return None
    finally:
        cursor.close()
        conn.close()
