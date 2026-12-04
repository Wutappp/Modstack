
# CSE 111 - Checkpoint 3
# ModStack
# Report Functions


# Statement 11: Users With More Than Two Mods
def users_with_multiple_mods(conn, min_mods=2):
    cur = conn.cursor()

    sql = """
        SELECT
            u.user_id,
            u.username,
            COUNT(m.mod_id) AS total_mods
        FROM Users u
        JOIN Mods m
            ON u.user_id = m.creator_id
        GROUP BY u.user_id, u.username
        HAVING COUNT(m.mod_id) > ?
        ORDER BY total_mods DESC
    """

    cur.execute(sql, (min_mods,))
    return cur.fetchall()


# Statement 12: Mods With Low Average Ratings
def low_rated_mods(conn, max_rating=3):
    cur = conn.cursor()

    sql = """
        SELECT
            m.mod_id,
            m.title,
            ROUND(AVG(r.rating), 2) AS average_rating,
            COUNT(r.review_id) AS total_reviews
        FROM Mods m
        JOIN Reviews r
            ON m.mod_id = r.mod_id
        GROUP BY m.mod_id, m.title
        HAVING AVG(r.rating) < ?
        ORDER BY average_rating ASC
    """

    cur.execute(sql, (max_rating,))
    return cur.fetchall()


# Statement 13: View Most Popular Mods
def most_popular_mods(conn, limit=10):
    cur = conn.cursor()

    sql = """
        SELECT
            m.mod_id,
            m.title AS mod_title,
            g.title AS game_title,
            m.download_count,
            ROUND(AVG(r.rating), 2) AS average_rating
        FROM Mods m
        JOIN Games g
            ON m.game_id = g.game_id
        LEFT JOIN Reviews r
            ON m.mod_id = r.mod_id
        GROUP BY
            m.mod_id,
            m.title,
            g.title,
            m.download_count
        ORDER BY
            m.download_count DESC,
            m.mod_id ASC
        LIMIT ?
    """

    cur.execute(sql, (limit,))
    return cur.fetchall()


# Statement 14: View Games With the Most Mods
def games_with_most_mods(conn):
    cur = conn.cursor()

    sql = """
        SELECT
            g.game_id,
            g.title AS game_title,
            COUNT(m.mod_id) AS total_mods
        FROM Games g
        LEFT JOIN Mods m
            ON g.game_id = m.game_id
        GROUP BY
            g.game_id,
            g.title
        ORDER BY
            total_mods DESC,
            g.title ASC
    """

    cur.execute(sql)
    return cur.fetchall()


# Statement 22: Find Users Who Never Uploaded a Mod
def users_without_mods(conn):
    cur = conn.cursor()

    sql = """
        SELECT
            u.user_id,
            u.username,
            u.email
        FROM Users u
        WHERE NOT EXISTS (
            SELECT 1
            FROM Mods m
            WHERE m.creator_id = u.user_id
        )
        ORDER BY u.username
    """

    cur.execute(sql)
    return cur.fetchall()


# Statement 23: View Mod Categories Statistics
def category_statistics(conn):
    cur = conn.cursor()

    sql = """
        WITH ModRatings AS (
            SELECT
                mod_id,
                AVG(rating) AS average_rating
            FROM Reviews
            GROUP BY mod_id
        ),
        CategoryStats AS (
            SELECT
                m.category,
                COUNT(m.mod_id) AS total_mods,
                COALESCE(SUM(m.download_count), 0)
                    AS total_downloads,
                ROUND(AVG(mr.average_rating), 2)
                    AS average_rating
            FROM Mods m
            LEFT JOIN ModRatings mr
                ON m.mod_id = mr.mod_id
            GROUP BY m.category
        )
        SELECT
            category,
            total_mods,
            total_downloads,
            average_rating,
            ROUND(
                100.0 * total_mods /
                NULLIF((SELECT COUNT(*) FROM Mods), 0),
                2
            ) AS percentage_of_mods
        FROM CategoryStats
        ORDER BY total_mods DESC, category ASC
    """

    cur.execute(sql)
    return cur.fetchall()


# Statement 29: Game Compatibility Coverage Report
def compatibility_coverage(conn):
    cur = conn.cursor()

    sql = """
        SELECT
            g.game_id,
            g.title AS game_title,
            COUNT(DISTINCT gv.game_version_id)
                AS total_versions,
            COUNT(DISTINCT CASE
                WHEN c.is_compatible = 1
                THEN CAST(c.mod_id AS TEXT) || ':' ||
                     CAST(c.game_version_id AS TEXT)
            END) AS compatible_pairings_count,
            COUNT(DISTINCT CASE
                WHEN c.is_compatible = 0
                THEN CAST(c.mod_id AS TEXT) || ':' ||
                     CAST(c.game_version_id AS TEXT)
            END) AS incompatible_pairings_count
        FROM Games g
        LEFT JOIN Game_Versions gv
            ON g.game_id = gv.game_id
        LEFT JOIN Compatibility c
            ON gv.game_version_id = c.game_version_id
        GROUP BY
            g.game_id,
            g.title
        ORDER BY
            compatible_pairings_count DESC,
            g.title ASC
    """

    cur.execute(sql)
    return cur.fetchall()

# Statement 33: Games Without Compatible Mods
# for Latest Game Version
def games_without_compatible_mods(conn):
    cur = conn.cursor()

    sql = """
        SELECT
            g.game_id,
            g.title AS game_title,
            gv.version_number AS latest_game_version,
            gv.release_date
        FROM Games g
        JOIN Game_Versions gv
            ON g.game_id = gv.game_id
        WHERE gv.release_date = (
            SELECT MAX(gv2.release_date)
            FROM Game_Versions gv2
            WHERE gv2.game_id = g.game_id
        )
        AND NOT EXISTS (
            SELECT 1
            FROM Mods m
            JOIN Compatibility c
                ON m.mod_id = c.mod_id
            WHERE m.game_id = g.game_id
                AND c.game_version_id = gv.game_version_id
                AND m.status = 'approved'
                AND c.is_compatible = 1
        )
        ORDER BY g.title ASC
    """

    cur.execute(sql)
    return cur.fetchall()
