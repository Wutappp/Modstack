
import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk, messagebox
from database import connect_db
import sqlite3
from datetime import date
from operations import OPERATIONS

BG = "#10151F"
SIDEBAR = "#171E2B"
HEADER = "#1B2332"
SURFACE = "#202B3B"
ACCENT = "#6366F1"
ACCENT_HOVER = "#818CF8"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
BORDER = "#303B50"
SUCCESS = "#34D399"
WARNING = "#FBBF24"
ERROR = "#F87171"


class ModStackUI:

    def __init__(self, root):
        self.root = root
        self.root.title("ModStack")
        self.root.geometry("1280x800")
        self.root.minsize(1000, 700)
        self.root.configure(bg=BG)

        self.conn = connect_db()
        self.role = tk.StringVar(value="Gamer")
        self.status = tk.StringVar(value="Database connected")

        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

        self.create_styles()
        self.create_layout()
        self.update_menu()

    def create_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            ".",
            background=BG,
            foreground=TEXT,
            font=("Arial", 11)
        )

        style.configure(
            "TButton",
            background=SURFACE,
            foreground=TEXT,
            bordercolor=BORDER,
            lightcolor=SURFACE,
            darkcolor=SURFACE,
            font=("Arial", 11),
            padding=8
        )

        style.map(
            "TButton",
            background=[
                ("pressed", ACCENT),
                ("active", BORDER)
            ]
        )

        style.configure(
            "Nav.TButton",
            background=SIDEBAR,
            foreground=TEXT,
            borderwidth=0,
            lightcolor=SIDEBAR,
            darkcolor=SIDEBAR,
            anchor="w",
            padding=(14, 7)
        )

        style.map(
            "Nav.TButton",
            background=[
                ("pressed", ACCENT),
                ("active", SURFACE)
            ]
        )

        style.configure(
            "Selected.Nav.TButton",
            background=ACCENT,
            foreground="white",
            borderwidth=0,
            lightcolor=ACCENT,
            darkcolor=ACCENT,
            anchor="w",
            padding=(14, 7)
        )

        style.map(
            "Selected.Nav.TButton",
            background=[
                ("pressed", ACCENT),
                ("active", ACCENT_HOVER)
            ]
        )

        style.configure(
            "Accent.TButton",
            background=ACCENT,
            foreground="white",
            borderwidth=0,
            lightcolor=ACCENT,
            darkcolor=ACCENT,
            font=("Arial", 11, "bold"),
            padding=(18, 8)
        )

        style.map(
            "Accent.TButton",
            background=[
                ("pressed", ACCENT),
                ("active", ACCENT_HOVER)
            ]
        )

        style.configure(
            "TEntry",
            fieldbackground=SURFACE,
            foreground=TEXT,
            insertcolor=TEXT,
            bordercolor=BORDER,
            lightcolor=BORDER,
            darkcolor=BORDER,
            padding=5
        )

        style.configure(
            "TCombobox",
            fieldbackground=SURFACE,
            background=SURFACE,
            foreground=TEXT,
            arrowcolor=TEXT,
            bordercolor=BORDER,
            padding=6
        )

        style.map(
            "TCombobox",
            fieldbackground=[("readonly", SURFACE)],
            foreground=[("readonly", TEXT)],
            selectbackground=[("readonly", SURFACE)],
            selectforeground=[("readonly", TEXT)]
        )

        self.root.option_add(
            "*TCombobox*Listbox.background", SURFACE
        )
        self.root.option_add(
            "*TCombobox*Listbox.foreground", TEXT
        )
        self.root.option_add(
            "*TCombobox*Listbox.selectBackground", ACCENT
        )

        style.configure(
            "Treeview",
            background=HEADER,
            fieldbackground=HEADER,
            foreground=TEXT,
            bordercolor=BORDER,
            borderwidth=0,
            font=("Arial", 11),
            rowheight=34
        )

        style.map(
            "Treeview",
            background=[("selected", ACCENT)],
            foreground=[("selected", "white")]
        )

        style.configure(
            "Treeview.Heading",
            background=SURFACE,
            foreground=TEXT,
            bordercolor=BORDER,
            lightcolor=SURFACE,
            darkcolor=SURFACE,
            font=("Arial", 11, "bold"),
            padding=9
        )

        style.map(
            "Treeview.Heading",
            background=[("active", BORDER)]
        )

        style.configure(
            "Vertical.TScrollbar",
            background=BORDER,
            troughcolor=BG,
            arrowcolor=TEXT,
            bordercolor=BG
        )

        style.configure(
            "Horizontal.TScrollbar",
            background=BORDER,
            troughcolor=BG,
            arrowcolor=TEXT,
            bordercolor=BG
        )

    def create_layout(self):
        header = tk.Frame(
            self.root,
            bg=HEADER,
            height=85
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        brand_frame = tk.Frame(header, bg=HEADER)
        brand_frame.pack(side="left", padx=25, pady=15)

        tk.Label(
            brand_frame,
            text="M",
            font=("Arial", 24, "bold"),
            bg=ACCENT,
            fg="white",
            width=2,
            height=1
        ).pack(side="left", padx=(0, 15))

        title_frame = tk.Frame(brand_frame, bg=HEADER)
        title_frame.pack(side="left")

        tk.Label(
            title_frame,
            text="ModStack",
            font=("Arial", 28, "bold"),
            bg=HEADER,
            fg=TEXT
        ).pack(anchor="w")

        tk.Label(
            title_frame,
            text="GAME MOD MANAGEMENT SYSTEM",
            font=("Arial", 10),
            bg=HEADER,
            fg=MUTED
        ).pack(anchor="w")

        role_frame = tk.Frame(header, bg=HEADER)
        role_frame.pack(side="right", padx=25, pady=12)

        tk.Label(
            role_frame,
            text="CURRENT ROLE",
            font=("Arial", 10, "bold"),
            bg=HEADER,
            fg=MUTED
        ).pack(anchor="w")

        role_menu = ttk.Combobox(
            role_frame,
            textvariable=self.role,
            values=[
                "Gamer",
                "Mod Developer",
                "Administrator"
            ],
            state="readonly",
            width=22,
            font=("Arial", 12)
        )

        role_menu.pack(pady=(5, 0))
        role_menu.bind("<<ComboboxSelected>>", self.update_menu)

        tk.Frame(
            self.root,
            bg=BORDER,
            height=1
        ).pack(fill="x")

        status_frame = tk.Frame(
            self.root,
            bg=HEADER,
            height=34
        )

        status_frame.pack(side="bottom", fill="x")
        status_frame.pack_propagate(False)

        tk.Label(
            status_frame,
            text="●",
            font=("Arial", 12),
            bg=HEADER,
            fg=SUCCESS
        ).pack(side="left", padx=(15, 5))

        self.status_label = tk.Label(
            status_frame,
            textvariable=self.status,
            font=("Arial", 10),
            bg=HEADER,
            fg=TEXT,
            anchor="w"
        )

        self.status_label.pack(
            side="left",
            fill="x",
            expand=True
        )

        tk.Label(
            status_frame,
            text="ModStack v1.0",
            font=("Arial", 10),
            bg=HEADER,
            fg=MUTED
        ).pack(side="right", padx=15)

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True)

        self.sidebar = tk.Frame(
            body,
            bg=SIDEBAR,
            width=290
        )

        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Frame(
            body,
            bg=BORDER,
            width=1
        ).pack(side="left", fill="y")

        self.content = tk.Frame(body, bg=BG)

        self.content.pack(
            side="left",
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

    def update_menu(self, event=None):
        for widget in self.sidebar.winfo_children():
            widget.destroy()

        self.nav_buttons = {}
        role = self.role.get()

        tk.Label(
            self.sidebar,
            text=role.upper() + " MENU",
            font=("Arial", 11, "bold"),
            bg=SIDEBAR,
            fg=MUTED
        ).pack(anchor="w", padx=20, pady=(15, 10))

        home_button = ttk.Button(
            self.sidebar,
            text="Home Dashboard",
            style="Nav.TButton",
            command=self.show_home
        )

        home_button.pack(fill="x", padx=10, pady=2)
        self.nav_buttons["Home Dashboard"] = home_button

        tk.Frame(
            self.sidebar,
            bg=BORDER,
            height=1
        ).pack(fill="x", padx=15, pady=8)

        if role == "Gamer":
            operations = [
                "Browse Mods by Category",
                "Search Mods by Game",
                "Search Compatible Mods",
                "Check Version Compatibility",
                "View Mod Reviews",
                "Submit Review",
                "Download Mod",
                "Top Rated Mods",
                "Gamer Review Leaderboard",
                "Recommended Mods",
                "Games Without Compatible Mods"
            ]

        elif role == "Mod Developer":
            operations = [
                "Publish Mod",
                "Update Mod Release",
                "Add Compatibility",
                "Update Compatibility",
                "Creator Portfolio",
                "Delete Rejected Mod",
                "Missing Latest Compatibility",
                "Creator Performance Ranking",
                "Games Without Compatible Mods"
            ]

        else:
            operations = [
                "View All Users",
                "View Pending Mods",
                "Approve Mod",
                "Reject Mod",
                "Delete Review",
                "Approve Trusted Creator Mods",
                "Cleanup Rejected Compatibility",
                "View Reports"
            ]

        for operation in operations:
            button = ttk.Button(
                self.sidebar,
                text=operation,
                style="Nav.TButton",
                command=lambda op=operation: self.show_operation(op)
            )

            button.pack(fill="x", padx=10, pady=2)
            self.nav_buttons[operation] = button

        self.show_home()

    def highlight_navigation(self, selected):
        for name, button in self.nav_buttons.items():
            if name == selected:
                button.configure(style="Selected.Nav.TButton")
            else:
                button.configure(style="Nav.TButton")

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_content()
        self.highlight_navigation("Home Dashboard")

        tk.Label(
            self.content,
            text="Welcome to ModStack",
            font=("Arial", 28, "bold"),
            bg=BG,
            fg=TEXT
        ).pack(anchor="w")

        tk.Label(
            self.content,
            text="Your game mod management dashboard",
            font=("Arial", 12),
            bg=BG,
            fg=MUTED
        ).pack(anchor="w", pady=(5, 10))

        tk.Label(
            self.content,
            text="Current Role: " + self.role.get(),
            font=("Arial", 12, "bold"),
            bg=BG,
            fg=ACCENT_HOVER
        ).pack(anchor="w", pady=(0, 10))

        queries = [
            (
                "Total Users",
                "SELECT COUNT(*) FROM Users",
                ACCENT_HOVER
            ),
            (
                "Total Games",
                "SELECT COUNT(*) FROM Games",
                "#60A5FA"
            ),
            (
                "Total Mods",
                "SELECT COUNT(*) FROM Mods",
                TEXT
            ),
            (
                "Approved Mods",
                "SELECT COUNT(*) FROM Mods WHERE status = 'approved'",
                SUCCESS
            ),
            (
                "Pending Mods",
                "SELECT COUNT(*) FROM Mods WHERE status = 'pending'",
                WARNING
            ),
            (
                "Rejected Mods",
                "SELECT COUNT(*) FROM Mods WHERE status = 'rejected'",
                ERROR
            ),
            (
                "Game Versions",
                "SELECT COUNT(*) FROM Game_Versions",
                "#60A5FA"
            ),
            (
                "Total Reviews",
                "SELECT COUNT(*) FROM Reviews",
                ACCENT_HOVER
            ),
            (
                "Compatibility Records",
                "SELECT COUNT(*) FROM Compatibility",
                TEXT
            )
        ]

        statistics = {}

        try:
            for label, query, color in queries:
                statistics[label] = self.conn.execute(
                    query
                ).fetchone()[0]

        except sqlite3.Error as error:
            messagebox.showerror("Database Error", str(error))
            self.set_status(
                "Unable to load dashboard statistics.",
                ERROR
            )
            return

        stats_frame = tk.Frame(self.content, bg=BG)
        stats_frame.pack(fill="x")

        for i, (label, query, color) in enumerate(queries):
            self.create_stat_card(
                stats_frame,
                label,
                statistics[label],
                color,
                i // 3,
                i % 3
            )

        for column in range(3):
            stats_frame.columnconfigure(
                column,
                weight=1,
                uniform="stats"
            )

        overview = tk.Frame(
            self.content,
            bg=HEADER,
            padx=18,
            pady=12
        )

        overview.pack(fill="x", pady=12)

        tk.Label(
            overview,
            text="Mod Approval Overview",
            font=("Arial", 14, "bold"),
            bg=HEADER,
            fg=TEXT
        ).pack(anchor="w")

        total = statistics["Total Mods"]

        statuses = [
            ("Approved Mods", SUCCESS),
            ("Pending Mods", WARNING),
            ("Rejected Mods", ERROR)
        ]

        bar = tk.Frame(
            overview,
            bg=BORDER,
            height=12
        )

        bar.pack(fill="x", pady=10)
        bar.grid_propagate(False)

        for i, (label, color) in enumerate(statuses):
            count = statistics[label]
            bar.columnconfigure(i, weight=count)

            if count > 0:
                tk.Frame(
                    bar,
                    bg=color
                ).grid(row=0, column=i, sticky="nsew")

        bar.rowconfigure(0, weight=1)

        legend = tk.Frame(overview, bg=HEADER)
        legend.pack(fill="x")

        for label, color in statuses:
            count = statistics[label]
            percentage = count / total * 100 if total else 0

            tk.Label(
                legend,
                text=f"{label}: {percentage:.1f}%",
                font=("Arial", 10),
                bg=HEADER,
                fg=color
            ).pack(side="left", padx=(0, 15))

        ttk.Button(
            self.content,
            text="Refresh Dashboard",
            command=self.show_home,
            style="Accent.TButton"
        ).pack(anchor="w", pady=5)

        self.set_status(
            "Database connected | " + self.role.get(),
            SUCCESS
        )

    def create_stat_card(
        self, parent, label, value, color, row, column
    ):
        card = tk.Frame(
            parent,
            bg=HEADER,
            highlightbackground=BORDER,
            highlightthickness=1,
            padx=15,
            pady=8
        )

        card.grid(
            row=row,
            column=column,
            padx=5,
            pady=5,
            sticky="nsew"
        )

        tk.Label(
            card,
            text=label,
            font=("Arial", 11),
            bg=HEADER,
            fg=MUTED
        ).pack(anchor="w")

        tk.Label(
            card,
            text=str(value),
            font=("Arial", 26, "bold"),
            bg=HEADER,
            fg=color
        ).pack(anchor="w", pady=(5, 0))

    def show_operation(self, operation, from_reports=False):
        if operation == "View Reports":
            self.show_reports()
            return

        self.clear_content()
        self.current_operation = operation
        config = OPERATIONS[operation]
        self.entries = {}

        if from_reports:
            self.highlight_navigation("View Reports")

            ttk.Button(
                self.content,
                text="← Back to Reports",
                command=self.show_reports
            ).pack(anchor="w", pady=(0, 8))

        else:
            self.highlight_navigation(operation)

        breadcrumb = self.role.get().upper()

        if from_reports:
            breadcrumb += " / REPORTS"
        else:
            breadcrumb += " / OPERATIONS"

        tk.Label(
            self.content,
            text=breadcrumb,
            font=("Arial", 10, "bold"),
            bg=BG,
            fg=MUTED
        ).pack(anchor="w")

        tk.Label(
            self.content,
            text=operation,
            font=("Arial", 25, "bold"),
            bg=BG,
            fg=TEXT
        ).pack(anchor="w", pady=(5, 5))

        tk.Label(
            self.content,
            text="Enter the required information to execute this operation.",
            font=("Arial", 11),
            bg=BG,
            fg=MUTED
        ).pack(anchor="w", pady=(0, 10))

        self.input_frame = tk.Frame(
            self.content,
            bg=HEADER,
            padx=15,
            pady=10,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        self.input_frame.pack(fill="x")

        tk.Label(
            self.input_frame,
            text="Query Parameters",
            font=("Arial", 13, "bold"),
            bg=HEADER,
            fg=TEXT
        ).grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(0, 5)
        )

        for i, field in enumerate(config["fields"]):
            name, label, data_type, default = field

            row = (i // 2) * 2 + 1
            column = i % 2

            tk.Label(
                self.input_frame,
                text=label,
                bg=HEADER,
                fg=MUTED,
                font=("Arial", 11)
            ).grid(
                row=row,
                column=column,
                padx=5,
                pady=(2, 1),
                sticky="w"
            )

            entry = ttk.Entry(
                self.input_frame,
                width=25
            )

            entry.grid(
                row=row + 1,
                column=column,
                padx=5,
                pady=(0, 3),
                sticky="ew"
            )

            entry.insert(0, str(default))
            self.entries[name] = entry

        for column in range(2):
            self.input_frame.columnconfigure(
                column,
                weight=1,
                uniform="inputs"
            )

        if not config["fields"]:
            tk.Label(
                self.input_frame,
                text="No input parameters required.",
                bg=HEADER,
                fg=MUTED,
                font=("Arial", 11)
            ).grid(
                row=1,
                column=0,
                columnspan=2,
                sticky="w"
            )

        button_row = max(
            2,
            ((len(config["fields"]) + 1) // 2) * 2 + 1
        )

        button_frame = tk.Frame(
            self.input_frame,
            bg=HEADER
        )

        button_frame.grid(
            row=button_row,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(10, 0)
        )

        ttk.Button(
            button_frame,
            text="Run Query",
            command=self.run_query,
            style="Accent.TButton"
        ).pack(side="left", padx=(0, 10))

        if config["fields"]:
            ttk.Button(
                button_frame,
                text="Reset Fields",
                command=self.reset_fields
            ).pack(side="left")

        results_header = tk.Frame(self.content, bg=BG)
        results_header.pack(fill="x", pady=(12, 5))

        tk.Label(
            results_header,
            text="Query Results",
            font=("Arial", 15, "bold"),
            bg=BG,
            fg=TEXT
        ).pack(side="left")

        self.result_count = tk.StringVar(value="Awaiting query")

        tk.Label(
            results_header,
            textvariable=self.result_count,
            font=("Arial", 10),
            bg=BG,
            fg=MUTED
        ).pack(side="right")

        self.create_results_table()
        self.set_status("Selected operation: " + operation, TEXT)

    def reset_fields(self):
        config = OPERATIONS[self.current_operation]

        for field in config["fields"]:
            name, label, data_type, default = field
            entry = self.entries[name]
            entry.delete(0, tk.END)
            entry.insert(0, str(default))

        self.set_status(
            "Input fields reset to default values.",
            TEXT
        )

    def run_query(self):
        config = OPERATIONS[self.current_operation]
        parameters = {}

        try:
            for field in config["fields"]:
                name, label, data_type, default = field
                value = self.entries[name].get().strip()

                if data_type in (int, float) and not value:
                    raise ValueError(label + " is required.")

                try:
                    value = data_type(value)
                except ValueError:
                    raise ValueError(label + " has an invalid value.")

                if name in ("rating", "max_rating"):
                    if not 1 <= value <= 5:
                        raise ValueError(
                            "Rating must be between 1 and 5."
                        )

                if name == "is_compatible":
                    if value not in (0, 1):
                        raise ValueError(
                            "Compatibility must be 0 or 1."
                        )

                if name.endswith("_id") and value <= 0:
                    raise ValueError(label + " must be positive.")

                if name == "limit" and value <= 0:
                    raise ValueError(
                        "Result limit must be positive."
                    )

                if name in ("min_mods", "min_approved"):
                    if value < 0:
                        raise ValueError(
                            label + " cannot be negative."
                        )

                if name == "file_size_mb" and value < 0:
                    raise ValueError(
                        "File size cannot be negative."
                    )

                if name in (
                    "created_at",
                    "uploaded_at",
                    "review_date",
                    "tested_date"
                ):
                    date.fromisoformat(value)

                if data_type is str and not value:
                    if "Optional" not in label and name != "comment":
                        raise ValueError(label + " is required.")

                parameters[name] = value

            if config.get("write", False):
                confirmed = messagebox.askyesno(
                    "Confirm Operation",
                    "Execute " + self.current_operation +
                    "?\n\nThis will modify the database."
                )

                if not confirmed:
                    self.set_status("Operation cancelled.", WARNING)
                    return

            result = config["function"](
                self.conn,
                **parameters
            )

            if isinstance(result, list):
                self.display_results(result)

            elif isinstance(result, int):
                self.table.delete(*self.table.get_children())
                self.table["columns"] = ()
                self.empty_message.place_forget()

                if config.get("insert_id", False):
                    message = (
                        "Record created successfully.\n"
                        "New record ID: " + str(result)
                    )

                elif result == 0:
                    message = "No matching records were modified."

                else:
                    message = (
                        str(result) +
                        " record(s) modified successfully."
                    )

                color = (
                    SUCCESS
                    if config.get("insert_id", False) or result > 0
                    else WARNING
                )

                messagebox.showinfo("Operation Result", message)

                self.result_count.set("Operation completed")

                self.empty_message.configure(
                    text=message,
                    fg=color
                )

                self.empty_message.place(
                    relx=0.5,
                    rely=0.5,
                    anchor="center"
                )

                self.set_status(
                    message.replace("\n", " "),
                    color
                )

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))
            self.set_status(str(error), ERROR)

        except sqlite3.Error as error:
            self.conn.rollback()
            messagebox.showerror("Database Error", str(error))
            self.set_status("Database operation failed.", ERROR)

        except Exception as error:
            messagebox.showerror("Error", str(error))
            self.set_status("Operation failed.", ERROR)

    def display_results(self, rows):
        self.table.delete(*self.table.get_children())
        self.table["columns"] = ()

        if not rows:
            self.result_count.set("0 records found")

            self.empty_message.configure(
                text="No matching records found.",
                fg=MUTED
            )

            self.empty_message.place(
                relx=0.5,
                rely=0.5,
                anchor="center"
            )

            self.set_status("No matching records found.", WARNING)
            return

        self.empty_message.place_forget()

        columns = list(rows[0].keys())
        self.table["columns"] = columns

        body_font = tkfont.Font(
            family="Arial",
            size=11
        )

        heading_font = tkfont.Font(
            family="Arial",
            size=11,
            weight="bold"
        )

        for index, column in enumerate(columns):
            heading = column.replace("_", " ").title()
            heading_width = heading_font.measure(heading)

            value_width = max(
                body_font.measure(
                    str(row[index])
                    if row[index] is not None
                    else ""
                )
                for row in rows
            )

            width = max(
                100,
                heading_width + 30,
                value_width + 30
            )

            self.table.heading(column, text=heading)

            self.table.column(
                column,
                width=width,
                minwidth=80,
                stretch=False,
                anchor="center"
            )

        for i, row in enumerate(rows):
            values = [
                "" if value is None else value
                for value in row
            ]

            tag = "even" if i % 2 == 0 else "odd"

            self.table.insert(
                "",
                "end",
                values=values,
                tags=(tag,)
            )

        self.table.xview_moveto(0)
        self.table.yview_moveto(0)

        self.result_count.set(
            str(len(rows)) + " records found"
        )

        self.set_status(
            str(len(rows)) + " result(s) found.",
            SUCCESS
        )

    def show_reports(self):
        self.clear_content()
        self.highlight_navigation("View Reports")

        ttk.Button(
            self.content,
            text="← Back to Administrator",
            command=self.show_home
        ).pack(anchor="w", pady=(0, 8))

        tk.Label(
            self.content,
            text="ADMINISTRATOR / REPORTS",
            font=("Arial", 10, "bold"),
            bg=BG,
            fg=MUTED
        ).pack(anchor="w")

        tk.Label(
            self.content,
            text="Analytics & Reports",
            font=("Arial", 26, "bold"),
            bg=BG,
            fg=TEXT
        ).pack(anchor="w", pady=(5, 5))

        tk.Label(
            self.content,
            text="Explore platform activity and database insights.",
            font=("Arial", 11),
            bg=BG,
            fg=MUTED
        ).pack(anchor="w", pady=(0, 10))

        reports = [
            (
                "Users With Multiple Mods",
                "Identify active mod creators."
            ),
            (
                "Low Rated Mods",
                "Identify mods with low ratings."
            ),
            (
                "Most Popular Mods",
                "Rank mods by download count."
            ),
            (
                "Games With Most Mods",
                "Compare game mod activity."
            ),
            (
                "Users Without Mods",
                "Find users without mod uploads."
            ),
            (
                "Category Statistics",
                "Analyze mod category statistics."
            ),
            (
                "Compatibility Coverage",
                "Review game version support."
            ),
            (
                "Games Without Compatible Mods",
                "Identify compatibility gaps."
            )
        ]

        report_frame = tk.Frame(self.content, bg=BG)
        report_frame.pack(fill="both", expand=True)

        for i, (name, description) in enumerate(reports):
            card = tk.Frame(
                report_frame,
                bg=HEADER,
                highlightbackground=BORDER,
                highlightthickness=1,
                padx=12,
                pady=6
            )

            card.grid(
                row=i // 2,
                column=i % 2,
                padx=5,
                pady=4,
                sticky="nsew"
            )

            tk.Label(
                card,
                text=name,
                font=("Arial", 12, "bold"),
                bg=HEADER,
                fg=TEXT,
                wraplength=260,
                justify="left"
            ).pack(anchor="w")

            tk.Label(
                card,
                text=description,
                font=("Arial", 10),
                bg=HEADER,
                fg=MUTED,
                wraplength=260,
                justify="left"
            ).pack(anchor="w", pady=(3, 4))

            ttk.Button(
                card,
                text="Open Report →",
                style="Accent.TButton",
                command=lambda report=name: self.show_operation(
                    report,
                    from_reports=True
                )
            ).pack(anchor="w")

        for column in range(2):
            report_frame.columnconfigure(
                column,
                weight=1,
                uniform="reports"
            )

        self.set_status(
            "Select a report to view database insights.",
            TEXT
        )

    def create_results_table(self):
        table_frame = tk.Frame(
            self.content,
            bg=HEADER,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        table_frame.pack(
            fill="both",
            expand=True,
            pady=(5, 0)
        )

        self.table = ttk.Treeview(
            table_frame,
            show="headings",
            height=4
        )

        self.table.tag_configure(
            "even",
            background=HEADER,
            foreground=TEXT
        )

        self.table.tag_configure(
            "odd",
            background=SURFACE,
            foreground=TEXT
        )

        vertical_scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        horizontal_scroll = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.table.xview
        )

        self.table.configure(
            yscrollcommand=vertical_scroll.set,
            xscrollcommand=horizontal_scroll.set
        )

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

        self.table.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        vertical_scroll.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        horizontal_scroll.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        self.empty_message = tk.Label(
            table_frame,
            text="Run a query to display results.",
            font=("Arial", 12),
            bg=HEADER,
            fg=MUTED
        )

        self.empty_message.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

    def set_status(self, message, color=TEXT):
        self.status.set(message)
        self.status_label.configure(fg=color)

    def close_app(self):
        self.conn.close()
        self.root.destroy()
