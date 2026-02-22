from connexion import get_connection

def ajouter_destination(pays, ville):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "INSERT INTO destination (pays_destination, ville_destination) VALUES (%s, %s)",
            (pays, ville)
        )
        conn.commit()
        return True
    except Exception as e:
        print("Erreur ajout destination :", e)
        return False
    finally:
        conn.close()

def chercher_destinations():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM destination ORDER BY pays_destination, ville_destination")
    return cursor.fetchall()

def chercher_villes_par_pays(pays):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ville_destination
        FROM destination
        WHERE pays_destination = %s
        ORDER BY ville_destination
    """, (pays,))

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [r[0] for r in rows]


def lister_pays():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DISTINCT pays_destination
        FROM destination
        ORDER BY pays_destination
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [r[0] for r in rows]


def get_id_destination(pays, ville):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT id_destination
        FROM destination
        WHERE pays_destination = %s
          AND ville_destination = %s
    """, (pays, ville))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    return row["id_destination"] if row else None
