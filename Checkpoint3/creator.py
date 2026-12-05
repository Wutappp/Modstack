# CSE 111 - Checkpoint 3
# ModStack
# Mod Developer (Creator) Functions


# Statement 07: Publish a New Mod
def publish_mod(
    conn, game_id, creator_id, title, description, category,
    created_at, version_tag, download_url, file_size_mb, uploaded_at
):
    cur = conn.cursor()

    sql = """
        INSERT INTO Mods (
            game_id, creator_id, title, description, category,
            status, created_at, version_tag, download_url, file_size_mb,
            download_count, uploaded_at
        )
        VALUES (?, ?, ?, ?, ?, 'pending', ?, ?, ?, ?, 0, ?)
    """

    with conn:
        cur.execute(sql, (
            game_id, creator_id, title, description, category,
            created_at, version_tag, download_url, file_size_mb, uploaded_at
        ))

    return cur.lastrowid


# Statement 10: Update Mod Release Version and File Details
def update_mod_release(
    conn, mod_id, creator_id, version_tag, download_url, file_size_mb, uploaded_at
):
    cur = conn.cursor()

    sql = """
        UPDATE Mods
        SET version_tag = ?,
            download_url = ?,
            file_size_mb = ?,
            uploaded_at = ?
        WHERE mod_id = ?
            AND creator_id = ?
    """

    with conn:
        cur.execute(sql, (
            version_tag, download_url, file_size_mb, uploaded_at,
            mod_id, creator_id
        ))

    return cur.rowcount


# Statement 18: Record New Mod Compatibility Entry
def add_compatibility(conn, mod_id, game_version_id, is_compatible, tested_date):
    cur = conn.cursor()

    sql = """
        INSERT INTO Compatibility (mod_id, game_version_id, is_compatible, tested_date)
        VALUES (?, ?, ?, ?)
    """

    with conn:
        cur.execute(sql, (mod_id, game_version_id, is_compatible, tested_date))

    return cur.rowcount


# Statement 19: Update Existing Compatibility Status
def update_compatibility(conn, mod_id, game_version_id, is_compatible, tested_date):
    cur = conn.cursor()

    sql = """
        UPDATE Compatibility
        SET is_compatible = ?,
            tested_date = ?
        WHERE mod_id = ?
            AND game_version_id = ?
    """

    with conn:
        cur.execute(sql, (is_compatible, tested_date, mod_id, game_version_id))

    return cur.rowcount


# Statement 20: Mod Developer Portfolio Summary
def creator_portfolio_summary(conn):
    cur = conn.cursor()

    sql = """
        SELECT
            u.user_id,
            u.username AS creator_username,
            COUNT(m.mod_id) AS total_mods,
            SUM(m.download_count) AS total_downloads,
            ROUND(AVG(m.file_size_mb), 2) AS avg_file_size_mb
        FROM Users u
        JOIN Mods m
            ON u.user_id = m.creator_id
        WHERE u.role = 'creator'
        GROUP BY u.user_id, u.username
        ORDER BY total_downloads DESC
    """

    cur.execute(sql)
    return cur.fetchall()


# Statement 21: Delete a Rejected Mod
def delete_rejected_mod(conn, mod_id, creator_id):
    cur = conn.cursor()

    sql = """
        DELETE FROM Mods
        WHERE mod_id = ?
            AND creator_id = ?
            AND status = 'rejected'
    """

    with conn:
        cur.execute(sql, (mod_id, creator_id))

    return cur.rowcount


# Statement 26: Mods Missing Compatibility Verification for Latest Game Version
def mods_missing_latest_compatibility(conn):
    cur = conn.cursor()

    sql = """
        SELECT
            m.mod_id,
            m.title AS mod_title,
            g.title AS game_title,
            u.username AS creator_username,
            gv.version_number AS latest_game_version
        FROM Mods m
        JOIN Games g
            ON m.game_id = g.game_id
        JOIN Users u
            ON m.creator_id = u.user_id
        JOIN Game_Versions gv
            ON g.game_id = gv.game_id
        WHERE m.status = 'approved'
            AND gv.release_date = (
                SELECT MAX(gv2.release_date)
                FROM Game_Versions gv2
                WHERE gv2.game_id = g.game_id
            )
            AND NOT EXISTS (
                SELECT 1
                FROM Compatibility c
                WHERE c.mod_id = m.mod_id
                    AND c.game_version_id = gv.game_version_id
            )
        ORDER BY g.title ASC, m.title ASC
    """

    cur.execute(sql)
    return cur.fetchall()


# Statement 28: Mod Developer Performance Dashboard With Ranking
def creator_performance_ranking(conn):
    cur = conn.cursor()

    sql = """
        WITH CreatorMods AS (
            SELECT
                u.user_id,
                u.username,
                COUNT(m.mod_id) AS approved_mods,
                COALESCE(SUM(m.download_count), 0) AS total_downloads
            FROM Users u
            JOIN Mods m
                ON u.user_id = m.creator_id
            WHERE u.role = 'creator'
                AND m.status = 'approved'
            GROUP BY u.user_id, u.username
        ),
        CreatorRatings AS (
            SELECT
                m.creator_id,
                ROUND(AVG(r.rating), 2) AS avg_creator_rating,
                COUNT(r.review_id) AS total_reviews_received
            FROM Mods m
            JOIN Reviews r
                ON m.mod_id = r.mod_id
            WHERE m.status = 'approved'
            GROUP BY m.creator_id
        )
        SELECT
            cm.user_id,
            cm.username,
            cm.approved_mods,
            cm.total_downloads,
            COALESCE(cr.avg_creator_rating, 0) AS avg_creator_rating,
            COALESCE(cr.total_reviews_received, 0) AS total_reviews_received,
            RANK() OVER (ORDER BY cm.total_downloads DESC) AS download_rank
        FROM CreatorMods cm
        LEFT JOIN CreatorRatings cr
            ON cm.user_id = cr.creator_id
        ORDER BY download_rank ASC
    """

    cur.execute(sql)
    return cur.fetchall()


# Statement 31: Bulk Approve Pending Mods by Trusted Creator
def approve_trusted_creator_mods(conn, min_approved=3):
    cur = conn.cursor()

    sql = """
        UPDATE Mods
        SET status = 'approved'
        WHERE status = 'pending'
            AND creator_id IN (
                SELECT creator_id
                FROM Mods
                WHERE status = 'approved'
                GROUP BY creator_id
                HAVING COUNT(mod_id) >= ?
            )
    """

    with conn:
        cur.execute(sql, (min_approved,))

    return cur.rowcount


# Statement 32: Clean Up Compatibility Records for Rejected Mods
def cleanup_rejected_compatibility(conn):
    cur = conn.cursor()

    sql = """
        DELETE FROM Compatibility
        WHERE mod_id IN (
            SELECT mod_id
            FROM Mods
            WHERE status = 'rejected'
        )
    """

    with conn:
        cur.execute(sql)

    return cur.rowcount