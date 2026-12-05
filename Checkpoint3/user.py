
# CSE 111 - Checkpoint 3
# ModStack
# Gamer Functions


# Statement 24: Multi-Criteria Gamer Mod Search
# With Compatibility and Ratings
def search_compatible_mods(conn, game_title="", category=""):
    cur = conn.cursor()

    sql = """
        SELECT
            g.title AS game_title,
            gv.version_number AS compatible_version,
            m.mod_id,
            m.title AS mod_title,
            m.category,
            u.username AS creator_username,
            m.download_count,
            COALESCE(ROUND(AVG(r.rating), 2), 0)
                AS average_rating,
            COUNT(DISTINCT r.review_id) AS total_reviews
        FROM Mods m
        JOIN Games g
            ON m.game_id = g.game_id
        JOIN Users u
            ON m.creator_id = u.user_id
        JOIN Compatibility c
            ON m.mod_id = c.mod_id
        JOIN Game_Versions gv
            ON c.game_version_id = gv.game_version_id
        LEFT JOIN Reviews r
            ON m.mod_id = r.mod_id
        WHERE m.status = 'approved'
            AND c.is_compatible = 1
            AND gv.game_id = m.game_id
            AND gv.release_date = (
                SELECT MAX(gv2.release_date)
                FROM Game_Versions gv2
                WHERE gv2.game_id = g.game_id
            )
            AND (? = '' OR g.title = ?)
            AND (? = '' OR m.category = ?)
        GROUP BY
            g.title,
            gv.version_number,
            m.mod_id,
            m.title,
            m.category,
            u.username,
            m.download_count
        ORDER BY
            g.title ASC,
            average_rating DESC,
            m.download_count DESC
    """

    cur.execute(sql, (
        game_title,
        game_title,
        category,
        category
    ))

    return cur.fetchall()

# Statement 06: Browse Approved Mods by Category
def browse_mods_by_category(conn, category="Graphics"):
    cur = conn.cursor()

    sql = """
        SELECT mod_id, game_id, title, version_tag, file_size_mb, download_count, download_url
        FROM Mods
        WHERE status = 'approved'
            AND category = ?
        ORDER BY download_count DESC
    """

    cur.execute(sql, (category,))
    return cur.fetchall()


# Statement 08: Submit a Gamer Review
def submit_review(conn, user_id, mod_id, rating, comment, review_date):
    cur = conn.cursor()

    sql = """
        INSERT INTO Reviews (user_id, mod_id, rating, comment, review_date)
        VALUES (?, ?, ?, ?, ?)
    """

    with conn:
        cur.execute(sql, (user_id, mod_id, rating, comment, review_date))

    return cur.lastrowid


# Statement 09: Increment Download Count on Mod Download
def download_mod(conn, mod_id):
    cur = conn.cursor()

    sql = """
        UPDATE Mods
        SET download_count = download_count + 1
        WHERE mod_id = ?
            AND status = 'approved'
    """

    with conn:
        cur.execute(sql, (mod_id,))

    return cur.rowcount


# Statement 15: Search Approved Mods for a Specific Game
def search_mods_by_game(conn, game_title):
    cur = conn.cursor()

    sql = """
        SELECT
            m.mod_id,
            m.title AS mod_title,
            u.username AS creator_username,
            m.category,
            m.version_tag,
            m.file_size_mb,
            m.download_count,
            m.download_url
        FROM Mods m
        JOIN Games g
            ON m.game_id = g.game_id
        JOIN Users u
            ON m.creator_id = u.user_id
        WHERE g.title = ?
            AND m.status = 'approved'
        ORDER BY m.download_count DESC
    """

    cur.execute(sql, (game_title,))
    return cur.fetchall()


# Statement 16: Check Mod Compatibility for a Specific Game Version
def check_version_compatibility(conn, game_title, version_number):
    cur = conn.cursor()

    sql = """
        SELECT
            g.title AS game_title,
            gv.version_number AS game_version,
            m.mod_id,
            m.title AS mod_title,
            m.version_tag AS mod_version,
            c.tested_date
        FROM Compatibility c
        JOIN Mods m
            ON c.mod_id = m.mod_id
        JOIN Game_Versions gv
            ON c.game_version_id = gv.game_version_id
        JOIN Games g
            ON gv.game_id = g.game_id
        WHERE g.title = ?
            AND gv.version_number = ?
            AND c.is_compatible = 1
            AND m.status = 'approved'
        ORDER BY m.title ASC
    """

    cur.execute(sql, (game_title, version_number))
    return cur.fetchall()


# Statement 17: View All Reviews for a Specific Mod
def view_mod_reviews(conn, mod_id):
    cur = conn.cursor()

    sql = """
        SELECT
            r.review_id,
            u.username AS reviewer,
            r.rating,
            r.comment,
            r.review_date
        FROM Reviews r
        JOIN Users u
            ON r.user_id = u.user_id
        WHERE r.mod_id = ?
        ORDER BY r.review_date DESC
    """

    cur.execute(sql, (mod_id,))
    return cur.fetchall()


# Statement 25: Top-Rated Mods Above Platform Average Rating
def top_rated_mods_above_avg(conn):
    cur = conn.cursor()

    sql = """
        SELECT
            m.mod_id,
            m.title AS mod_title,
            g.title AS game_title,
            ROUND(AVG(r.rating), 2) AS mod_avg_rating,
            COUNT(r.review_id) AS review_count
        FROM Mods m
        JOIN Games g
            ON m.game_id = g.game_id
        JOIN Reviews r
            ON m.mod_id = r.mod_id
        WHERE m.status = 'approved'
        GROUP BY m.mod_id, m.title, g.title
        HAVING AVG(r.rating) > (
            SELECT AVG(rating)
            FROM Reviews
        )
        ORDER BY mod_avg_rating DESC, review_count DESC
    """

    cur.execute(sql)
    return cur.fetchall()


# Statement 27: Gamer Activity and Review Engagement Leaderboard
def gamer_review_leaderboard(conn):
    cur = conn.cursor()

    sql = """
        SELECT
            u.user_id,
            u.username,
            COUNT(r.review_id) AS reviews_written,
            COALESCE(ROUND(AVG(r.rating), 2), 0) AS avg_rating_given,
            SUM(CASE WHEN r.rating >= 4 THEN 1 ELSE 0 END) AS positive_reviews,
            SUM(CASE WHEN r.rating <= 3 THEN 1 ELSE 0 END) AS critical_reviews
        FROM Users u
        LEFT JOIN Reviews r
            ON u.user_id = r.user_id
        WHERE u.role = 'user'
        GROUP BY u.user_id, u.username
        ORDER BY reviews_written DESC, u.username ASC
    """

    cur.execute(sql)
    return cur.fetchall()


# Statement 30: Recommended Mods for a Specific Gamer Based on Past High Ratings
def recommend_mods_for_gamer(conn, user_id, limit=10):
    cur = conn.cursor()

    sql = """
        SELECT DISTINCT
            m.mod_id,
            m.title AS recommended_mod,
            g.title AS game_title,
            m.category,
            m.download_count
        FROM Mods m
        JOIN Games g
            ON m.game_id = g.game_id
        WHERE m.status = 'approved'
            AND (
                m.game_id IN (
                    SELECT m2.game_id
                    FROM Reviews r2
                    JOIN Mods m2 ON r2.mod_id = m2.mod_id
                    WHERE r2.user_id = ? AND r2.rating >= 4
                )
                OR m.category IN (
                    SELECT m3.category
                    FROM Reviews r3
                    JOIN Mods m3 ON r3.mod_id = m3.mod_id
                    WHERE r3.user_id = ? AND r3.rating >= 4
                )
            )
            AND m.mod_id NOT IN (
                SELECT r4.mod_id
                FROM Reviews r4
                WHERE r4.user_id = ?
            )
        ORDER BY m.download_count DESC
        LIMIT ?
    """

    cur.execute(sql, (user_id, user_id, user_id, limit))
    return cur.fetchall()