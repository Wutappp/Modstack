# CSE 111 - Checkpoint 3
# ModStack
# Administrator Functions


# Statement 01: View All Registered Users
def view_all_users(conn):
    cur = conn.cursor()

    sql = """
        SELECT user_id, username, email, role, joined_date
        FROM Users
        ORDER BY joined_date DESC
    """

    cur.execute(sql)
    return cur.fetchall()


# Statement 02: View Pending Mods
def view_pending_mods(conn):
    cur = conn.cursor()

    sql = """
        SELECT mod_id, title, creator_id, status, created_at
        FROM Mods
        WHERE status = 'pending'
        ORDER BY created_at ASC
    """

    cur.execute(sql)
    return cur.fetchall()


# Statement 03: Approve a Pending Mod
def approve_mod(conn, mod_id):
    cur = conn.cursor()

    sql = """
        UPDATE Mods
        SET status = 'approved'
        WHERE mod_id = ?
            AND status = 'pending'
    """

    with conn:
        cur.execute(sql, (mod_id,))

    return cur.rowcount


# Statement 04: Delete a Selected Review
def delete_review(conn, review_id):
    cur = conn.cursor()

    sql = """
        DELETE FROM Reviews
        WHERE review_id = ?
    """

    with conn:
        cur.execute(sql, (review_id,))

    return cur.rowcount


# Statement 05: Reject a Pending Mod
def reject_mod(conn, mod_id):
    cur = conn.cursor()

    sql = """
        UPDATE Mods
        SET status = 'rejected'
        WHERE mod_id = ?
            AND status = 'pending'
    """

    with conn:
        cur.execute(sql, (mod_id,))

    return cur.rowcount