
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
