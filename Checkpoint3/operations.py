
# CSE 111 - Checkpoint 3
# ModStack Query Configuration

import admin
import user
import creator
import reports

from datetime import date

TODAY = date.today().isoformat()


# Input configuration:
# (Parameter Name, Display Label, Data Type, Default Value)

OPERATIONS = {

    # ==========================================
    # GAMER OPERATIONS
    # ==========================================

    "Browse Mods by Category": {
        "function": user.browse_mods_by_category,
        "fields": [
            ("category", "Category", str, "Graphics")
        ]
    },

    "Search Mods by Game": {
        "function": user.search_mods_by_game,
        "fields": [
            ("game_title", "Game Title", str, "Minecraft")
        ]
    },

    "Search Compatible Mods": {
        "function": user.search_compatible_mods,
        "fields": [
            ("game_title", "Game Title (Optional)", str, ""),
            ("category", "Category (Optional)", str, "")
        ]
    },

    "Check Version Compatibility": {
        "function": user.check_version_compatibility,
        "fields": [
            ("game_title", "Game Title", str, "Minecraft"),
            ("version_number", "Game Version", str, "1.21")
        ]
    },

    "View Mod Reviews": {
        "function": user.view_mod_reviews,
        "fields": [
            ("mod_id", "Mod ID", int, "")
        ]
    },

    "Submit Review": {
        "function": user.submit_review,
        "write": True,
        "insert_id": True,
        "fields": [
            ("user_id", "User ID", int, ""),
            ("mod_id", "Mod ID", int, ""),
            ("rating", "Rating (1-5)", int, ""),
            ("comment", "Review Comment", str, ""),
            ("review_date", "Review Date", str, TODAY)
        ]
    },

    "Download Mod": {
        "function": user.download_mod,
        "write": True,
        "fields": [
            ("mod_id", "Mod ID", int, "")
        ]
    },

    "Top Rated Mods": {
        "function": user.top_rated_mods_above_avg,
        "fields": []
    },

    "Gamer Review Leaderboard": {
        "function": user.gamer_review_leaderboard,
        "fields": []
    },

    "Recommended Mods": {
        "function": user.recommend_mods_for_gamer,
        "fields": [
            ("user_id", "User ID", int, ""),
            ("limit", "Result Limit", int, "10")
        ]
    },


    # ==========================================
    # MOD DEVELOPER OPERATIONS
    # ==========================================

    "Publish Mod": {
        "function": creator.publish_mod,
        "write": True,
        "insert_id": True,
        "fields": [
            ("game_id", "Game ID", int, ""),
            ("creator_id", "Creator ID", int, ""),
            ("title", "Mod Title", str, ""),
            ("description", "Description", str, ""),
            ("category", "Category", str, ""),
            ("created_at", "Created Date", str, TODAY),
            ("version_tag", "Mod Version", str, "1.0"),
            ("download_url", "Download URL", str, ""),
            ("file_size_mb", "File Size (MB)", float, ""),
            ("uploaded_at", "Upload Date", str, TODAY)
        ]
    },

    "Update Mod Release": {
        "function": creator.update_mod_release,
        "write": True,
        "fields": [
            ("mod_id", "Mod ID", int, ""),
            ("creator_id", "Creator ID", int, ""),
            ("version_tag", "New Version", str, ""),
            ("download_url", "Download URL", str, ""),
            ("file_size_mb", "File Size (MB)", float, ""),
            ("uploaded_at", "Upload Date", str, TODAY)
        ]
    },

    "Add Compatibility": {
        "function": creator.add_compatibility,
        "write": True,
        "fields": [
            ("mod_id", "Mod ID", int, ""),
            ("game_version_id", "Game Version ID", int, ""),
            ("is_compatible", "Compatible (0 or 1)", int, "1"),
            ("tested_date", "Tested Date", str, TODAY)
        ]
    },

    "Update Compatibility": {
        "function": creator.update_compatibility,
        "write": True,
        "fields": [
            ("mod_id", "Mod ID", int, ""),
            ("game_version_id", "Game Version ID", int, ""),
            ("is_compatible", "Compatible (0 or 1)", int, "1"),
            ("tested_date", "Tested Date", str, TODAY)
        ]
    },

    "Creator Portfolio": {
        "function": creator.creator_portfolio_summary,
        "fields": []
    },

    "Delete Rejected Mod": {
        "function": creator.delete_rejected_mod,
        "write": True,
        "fields": [
            ("mod_id", "Mod ID", int, ""),
            ("creator_id", "Creator ID", int, "")
        ]
    },

    "Missing Latest Compatibility": {
        "function": creator.mods_missing_latest_compatibility,
        "fields": []
    },

    "Creator Performance Ranking": {
        "function": creator.creator_performance_ranking,
        "fields": []
    },


    # ==========================================
    # ADMINISTRATOR OPERATIONS
    # ==========================================

    "View All Users": {
        "function": admin.view_all_users,
        "fields": []
    },

    "View Pending Mods": {
        "function": admin.view_pending_mods,
        "fields": []
    },

    "Approve Mod": {
        "function": admin.approve_mod,
        "write": True,
        "fields": [
            ("mod_id", "Mod ID", int, "")
        ]
    },

    "Reject Mod": {
        "function": admin.reject_mod,
        "write": True,
        "fields": [
            ("mod_id", "Mod ID", int, "")
        ]
    },

    "Delete Review": {
        "function": admin.delete_review,
        "write": True,
        "fields": [
            ("review_id", "Review ID", int, "")
        ]
    },

    "Approve Trusted Creator Mods": {
        "function": creator.approve_trusted_creator_mods,
        "write": True,
        "fields": [
            ("min_approved", "Minimum Approved Mods", int, "3")
        ]
    },

    "Cleanup Rejected Compatibility": {
        "function": creator.cleanup_rejected_compatibility,
        "write": True,
        "fields": []
    },


    # ==========================================
    # REPORT OPERATIONS
    # ==========================================

    "Users With Multiple Mods": {
        "function": reports.users_with_multiple_mods,
        "fields": [
            ("min_mods", "More Than This Many Mods", int, "2")
        ]
    },

    "Low Rated Mods": {
        "function": reports.low_rated_mods,
        "fields": [
            ("max_rating", "Rating Below", float, "3")
        ]
    },

    "Most Popular Mods": {
        "function": reports.most_popular_mods,
        "fields": [
            ("limit", "Result Limit", int, "10")
        ]
    },

    "Games With Most Mods": {
        "function": reports.games_with_most_mods,
        "fields": []
    },

    "Users Without Mods": {
        "function": reports.users_without_mods,
        "fields": []
    },

    "Category Statistics": {
        "function": reports.category_statistics,
        "fields": []
    },

    "Compatibility Coverage": {
        "function": reports.compatibility_coverage,
        "fields": []
    },

    "Games Without Compatible Mods": {
        "function": reports.games_without_compatible_mods,
        "fields": []
    }
}
