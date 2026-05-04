import customtkinter as ctk
import json
from tkinter import filedialog
from pathlib import Path
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from PIL import Image, ImageDraw, ImageOps
from backend.rippler_planner import StreakManager, Task, GradeManager, Grade, ProgressTracker

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class RipplePlannerApp(ctk.CTk):
    ASSET_DIR = Path(__file__).resolve().parent / "assets"
    ICON_DIR = ASSET_DIR / "icons"
    ACCOUNT_FILE = ASSET_DIR / "account.json"
    DEFAULT_AVATAR = ASSET_DIR / "rp_avatar.png"
    WAVE_IMAGE = ASSET_DIR / "rp_wave.png"
    STUDY_IMAGE = ASSET_DIR / "rp_study.png"
    ACHIEVEMENT_IMAGE = ASSET_DIR / "rp_achievement.png"
    TARGET_IMAGE = ASSET_DIR / "rp_target.png"
    TROPHY_IMAGE = ASSET_DIR / "rp_trophy_large.png"
    BG_COLOR = "#0f172a"
    TOP_BAR = "#111827"
    SIDEBAR_COLOR = "#111827"
    CARD_COLOR = "#1e293b"
    CARD_ALT = "#172033"
    MUTED_TEXT = "#94a3b8"
    BORDER = "#263449"
    TASK_BUTTON = "#334155"
    TASK_HOVER = "#475569"
    ACCENT = "#6d3fd8"
    ACCENT_HOVER = "#7c3aed"

    def __init__(self, planner, grade_manager=None, streak_manager=None, progress_tracker=None):
        super().__init__()

        self.planner = planner
        self.grade_manager = grade_manager or GradeManager()
        self.streak_manager = streak_manager or StreakManager()
        self.progress_tracker = progress_tracker or ProgressTracker()
        self.current_page = "Home"
        self.task_filter = "Today"
        self.account_name = "Armaan"
        self.account_tagline = "Keep going, your ripple matters."
        self.profile_image_path = None
        self.load_account()
        self.profile_ctk_image = self.create_default_profile_image(40)
        self.settings_profile_image = self.create_default_profile_image(88)
        self.sidebar_wave_image = self.create_asset_image(self.WAVE_IMAGE, (88, 58))
        self.motivation_wave_image = self.create_asset_image(self.WAVE_IMAGE, (98, 62))
        self.study_image = self.create_asset_image(self.STUDY_IMAGE, (95, 70))
        self.achievement_image = self.create_asset_image(self.ACHIEVEMENT_IMAGE, (112, 72))
        self.target_image = self.create_asset_image(self.TARGET_IMAGE, (68, 46))
        self.trophy_image = self.create_asset_image(self.TROPHY_IMAGE, (110, 80))
        self.icons = self.load_icons()

        if len(self.grade_manager.get_grades()) == 0:
            self.grade_manager.add_grade(Grade("Math", 92, 4))
            self.grade_manager.add_grade(Grade("Physics", 85, 4))
            self.grade_manager.add_grade(Grade("Computer Science", 78, 4))
            self.grade_manager.add_grade(Grade("English", 88, 3))
            self.grade_manager.add_grade(Grade("Islamiat", 81, 2))

        self.title("RipplePlanner")
        self.geometry("1120x690")
        self.minsize(980, 640)
        self.configure(fg_color=self.BG_COLOR)

        self.sidebar = ctk.CTkFrame(self, width=190, fg_color=self.SIDEBAR_COLOR, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.shell = ctk.CTkFrame(self, fg_color=self.BG_COLOR, corner_radius=0)
        self.shell.pack(side="right", expand=True, fill="both")

        self.window_bar = ctk.CTkFrame(self.shell, height=42, fg_color=self.TOP_BAR, corner_radius=0)
        self.window_bar.pack(fill="x")
        self.window_bar.pack_propagate(False)
        ctk.CTkLabel(
            self.window_bar,
            text="RipplePlanner",
            font=("Arial", 12, "bold"),
            text_color=self.MUTED_TEXT
        ).pack(side="left", padx=18)
        ctk.CTkLabel(
            self.window_bar,
            text="<  []  X",
            font=("Arial", 12),
            text_color=self.MUTED_TEXT
        ).pack(side="right", padx=18)

        self.footer = ctk.CTkFrame(self.shell, height=32, fg_color="#172033", corner_radius=16)
        self.footer.pack(side="bottom", fill="x", padx=20, pady=(0, 8))
        self.footer.pack_propagate(False)
        self.footer_label = ctk.CTkLabel(
            self.footer,
            text="*  Stay consistent. Keep building your ripple. The world is better with you in it.",
            font=("Arial", 13),
            text_color=self.MUTED_TEXT
        )
        self.footer_label.pack(expand=True)

        self.main_frame = ctk.CTkFrame(self.shell, fg_color=self.BG_COLOR, corner_radius=0)
        self.main_frame.pack(side="top", expand=True, fill="both")

        self.sidebar_buttons = {}
        self.create_sidebar()
        self.show_home()

    def create_card(self, parent, **pack_options):
        card = ctk.CTkFrame(
            parent,
            corner_radius=10,
            fg_color=self.CARD_COLOR,
            border_width=1,
            border_color=self.BORDER
        )
        card.pack(**pack_options)
        return card

    def create_default_profile_image(self, size):
        if self.DEFAULT_AVATAR.exists():
            return self.create_profile_image_from_file(self.DEFAULT_AVATAR, size)

        image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        draw.ellipse((0, 0, size - 1, size - 1), fill="#334155")
        initial = self.account_name[:1].upper() if self.account_name else "A"
        draw.text((size // 2, size // 2), initial, fill="white", anchor="mm")
        return ctk.CTkImage(light_image=image, dark_image=image, size=(size, size))

    def create_asset_image(self, path, size):
        if not Path(path).exists():
            image = Image.new("RGBA", size, (0, 0, 0, 0))
        else:
            image = Image.open(path).convert("RGBA")
            image.thumbnail(size, Image.Resampling.LANCZOS)
        return ctk.CTkImage(light_image=image, dark_image=image, size=size)

    def load_icons(self):
        icon_specs = {
            "home": ("home.png", (22, 22)),
            "tasks": ("tasks.png", (22, 22)),
            "grades": ("grades.png", (22, 22)),
            "stats": ("stats.png", (22, 22)),
            "settings": ("settings.png", (22, 22)),
            "wave": ("wave.png", (58, 42)),
            "book": ("book.png", (54, 54)),
            "diamond": ("diamond.png", (58, 58)),
            "trophy": ("trophy.png", (64, 48)),
            "gpa_ring": ("gpa_ring.png", (188, 188)),
        }
        icons = {}
        for key, (filename, size) in icon_specs.items():
            path = self.ICON_DIR / filename
            if path.exists():
                image = Image.open(path).convert("RGBA")
            else:
                image = Image.new("RGBA", size, (0, 0, 0, 0))
            icons[key] = ctk.CTkImage(light_image=image, dark_image=image, size=size)
        return icons

    def create_profile_image_from_file(self, path, size):
        image = Image.open(path).convert("RGBA")
        image = ImageOps.fit(image, (size, size), method=Image.Resampling.LANCZOS)
        mask = Image.new("L", (size, size), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, size - 1, size - 1), fill=255)
        image.putalpha(mask)
        return ctk.CTkImage(light_image=image, dark_image=image, size=(size, size))

    def refresh_account_ui(self):
        if self.profile_image_path:
            try:
                self.profile_ctk_image = self.create_profile_image_from_file(self.profile_image_path, 40)
                self.settings_profile_image = self.create_profile_image_from_file(self.profile_image_path, 88)
            except Exception:
                self.profile_image_path = None
                self.profile_ctk_image = self.create_default_profile_image(40)
                self.settings_profile_image = self.create_default_profile_image(88)
        else:
            self.profile_ctk_image = self.create_default_profile_image(40)
            self.settings_profile_image = self.create_default_profile_image(88)

        if hasattr(self, "sidebar_avatar"):
            self.sidebar_avatar.configure(image=self.profile_ctk_image)
        if hasattr(self, "sidebar_name_label"):
            self.sidebar_name_label.configure(text=self.account_name)
        if hasattr(self, "sidebar_tagline_label"):
            self.sidebar_tagline_label.configure(text=self.account_tagline)

    def load_account(self):
        if not self.ACCOUNT_FILE.exists():
            return
        try:
            data = json.loads(self.ACCOUNT_FILE.read_text())
            self.account_name = data.get("name", self.account_name)
            self.account_tagline = data.get("tagline", self.account_tagline)
            profile_path = data.get("profile_image_path")
            if profile_path and Path(profile_path).exists():
                self.profile_image_path = profile_path
        except Exception:
            pass

    def save_account_file(self):
        self.ASSET_DIR.mkdir(exist_ok=True)
        data = {
            "name": self.account_name,
            "tagline": self.account_tagline,
            "profile_image_path": self.profile_image_path,
        }
        self.ACCOUNT_FILE.write_text(json.dumps(data, indent=2))

    def create_stat_card(self, parent, title, value, accent_color="white", icon_text=None):
        card = ctk.CTkFrame(parent, corner_radius=10, fg_color=self.CARD_COLOR)
        card.pack(side="left", expand=True, fill="both", padx=5, pady=5)

        if icon_text:
            ctk.CTkLabel(
                card,
                text=icon_text,
                font=("Arial", 22, "bold"),
                text_color=accent_color
            ).pack(anchor="center", pady=(10, 0))

        ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 24, "bold"),
            text_color=accent_color
        ).pack(anchor="center", pady=((6 if icon_text else 16), 0))

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 10),
            text_color=self.MUTED_TEXT
        ).pack(anchor="center", pady=(0, 14))

    def create_sidebar_button(self, text, command):
        icon_key = text.lower()
        button = ctk.CTkButton(
            self.sidebar,
            text=text,
            image=self.icons.get(icon_key),
            compound="left",
            command=command,
            width=154,
            height=40,
            corner_radius=9,
            fg_color="transparent",
            hover_color=self.TASK_HOVER,
            anchor="w",
            font=("Arial", 12)
        )
        button.pack(padx=18, pady=7)
        self.sidebar_buttons[text] = button

    def set_active_page(self, page):
        self.current_page = page
        for name, button in self.sidebar_buttons.items():
            if name == page:
                button.configure(fg_color=self.ACCENT, text_color="white")
            else:
                button.configure(fg_color="transparent", text_color="white")

    def create_sidebar(self):
        ctk.CTkLabel(self.sidebar, text="", image=self.icons.get("wave")).pack(anchor="w", padx=24, pady=(24, 4))
        self.brand_label = ctk.CTkLabel(
            self.sidebar,
            text="RipplePlanner",
            font=("Arial", 14, "bold"),
            text_color="white"
        )
        self.brand_label.pack(anchor="w", padx=22, pady=(0, 26))

        self.create_sidebar_button("Home", self.show_home)
        self.create_sidebar_button("Tasks", self.show_tasks)
        self.create_sidebar_button("Grades", self.show_grades)
        self.create_sidebar_button("Stats", self.show_stats)
        self.create_sidebar_button("Settings", self.show_settings)

        profile = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        profile.pack(side="bottom", fill="x", padx=15, pady=24)

        self.sidebar_avatar = ctk.CTkLabel(profile, text="", image=self.profile_ctk_image, width=40, height=40)
        self.sidebar_avatar.pack(side="left", padx=(0, 10))

        profile_text = ctk.CTkFrame(profile, fg_color="transparent")
        profile_text.pack(side="left", fill="x", expand=True)
        self.sidebar_name_label = ctk.CTkLabel(profile_text, text=self.account_name, font=("Arial", 12, "bold"))
        self.sidebar_name_label.pack(anchor="w")
        self.sidebar_tagline_label = ctk.CTkLabel(
            profile_text,
            text=self.account_tagline,
            font=("Arial", 10),
            text_color=self.MUTED_TEXT,
            wraplength=95,
            justify="left"
        )
        self.sidebar_tagline_label.pack(anchor="w")

    def clear_main(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def page_header(self, title, subtitle=None, action_text=None, action_command=None):
        header = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        header.pack(fill="x", padx=34, pady=(24, 16))

        text_box = ctk.CTkFrame(header, fg_color="transparent")
        text_box.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(text_box, text=title, font=("Arial", 24, "bold")).pack(anchor="w")
        if subtitle:
            ctk.CTkLabel(text_box, text=subtitle, font=("Arial", 14), text_color=self.MUTED_TEXT).pack(anchor="w", pady=(5, 0))

        if action_text and action_command:
            ctk.CTkButton(
                header,
                text=action_text,
                width=120,
                height=36,
                corner_radius=7,
                fg_color=self.ACCENT,
                hover_color=self.ACCENT_HOVER,
                command=action_command
            ).pack(side="right")

    def get_task_status(self, task):
        if task.completed:
            return "Completed"
        if task.days_until_due <= 3:
            return "Today"
        return "Upcoming"

    def filtered_tasks(self):
        tasks = self.planner.get_tasks()
        if self.task_filter == "Completed":
            return [task for task in tasks if task.completed]
        if self.task_filter == "Upcoming":
            return [task for task in tasks if not task.completed and task.days_until_due > 3]
        return tasks

    def show_home(self):
        self.clear_main()
        self.set_active_page("Home")

        ripple_score = self.planner.calculate_total_points()
        completed_tasks = self.planner.count_completed_tasks()
        gpa = self.grade_manager.calculate_gpa()

        header = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        header.pack(fill="x", padx=34, pady=(24, 16))
        header_text = ctk.CTkFrame(header, fg_color="transparent")
        header_text.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(header_text, text=f"Good evening, {self.account_name}!", font=("Arial", 24, "bold")).pack(anchor="w")
        ctk.CTkLabel(
            header_text,
            text="Let's keep building your ripple.",
            font=("Arial", 14),
            text_color=self.MUTED_TEXT
        ).pack(anchor="w", pady=(4, 0))

        self.create_mini_metric(header, "🔥", "Streak", f"{self.streak_manager.get_streak()}")
        self.create_mini_metric(header, "◔", "Ripple Score", f"{ripple_score}/1000")

        top_row = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        top_row.pack(fill="both", expand=True, padx=30, pady=(0, 12))

        ripple_card = self.create_card(top_row, side="left", fill="both", expand=True, padx=(0, 8), pady=0)
        focus_card = self.create_card(top_row, side="left", fill="both", expand=True, padx=(8, 0), pady=0)

        ctk.CTkLabel(ripple_card, text="Ripple Score", font=("Arial", 15, "bold")).pack(anchor="w", padx=20, pady=(16, 8))

        score_body = ctk.CTkFrame(ripple_card, fg_color="transparent")
        score_body.pack(fill="both", expand=True, padx=20, pady=(0, 16))

        score_ring = ctk.CTkFrame(score_body, width=152, height=152, corner_radius=76, fg_color="#6366f1")
        score_ring.pack(side="left", padx=(0, 24), pady=4)
        score_ring.pack_propagate(False)
        score_circle = ctk.CTkFrame(score_ring, width=116, height=116, corner_radius=58, fg_color=self.BG_COLOR)
        score_circle.pack(expand=True)
        score_circle.pack_propagate(False)
        ctk.CTkLabel(score_circle, text=str(ripple_score), font=("Arial", 34, "bold")).pack(expand=True)
        ctk.CTkLabel(score_circle, text="/1000", font=("Arial", 12), text_color=self.MUTED_TEXT).pack(pady=(0, 22))

        score_info = ctk.CTkFrame(score_body, fg_color="transparent")
        score_info.pack(side="left", fill="both", expand=True)
        ctk.CTkLabel(score_info, text="Level", font=("Arial", 12), text_color=self.MUTED_TEXT).pack(anchor="w", pady=(18, 0))
        ctk.CTkLabel(score_info, text="Wave Maker", font=("Arial", 15, "bold")).pack(anchor="w")
        ctk.CTkLabel(
            score_info,
            text=f"🔥 {self.streak_manager.get_streak()} Day Streak",
            font=("Arial", 13),
            text_color=self.MUTED_TEXT
        ).pack(anchor="w", pady=(12, 0))
        ctk.CTkLabel(score_info, text="Progress to next level", font=("Arial", 12), text_color=self.MUTED_TEXT).pack(anchor="w", pady=(10, 0))
        progress = min(ripple_score / 1000, 1)
        bar = ctk.CTkProgressBar(score_info, height=8, progress_color="#a78bfa")
        bar.pack(fill="x", pady=(6, 0))
        bar.set(progress)
        ctk.CTkLabel(score_info, text=f"{int(progress * 100)}%", font=("Arial", 12), text_color=self.MUTED_TEXT).pack(anchor="e")

        focus_header = ctk.CTkFrame(focus_card, fg_color="transparent")
        focus_header.pack(fill="x", padx=20, pady=(12, 4))
        ctk.CTkLabel(focus_header, text="Today's Focus", font=("Arial", 15, "bold")).pack(side="left")
        ctk.CTkLabel(focus_header, text="", image=self.study_image).pack(side="right")
        today_tasks = self.planner.get_tasks()
        if len(today_tasks) == 0:
            ctk.CTkLabel(
                focus_card,
                text="No focus tasks due soon.",
                font=("Arial", 14),
                text_color=self.MUTED_TEXT
            ).pack(padx=20, pady=18)
        else:
            for task in today_tasks[:4]:
                self.create_focus_task_button(focus_card, task)

        ctk.CTkButton(
            focus_card,
            text="+ Add Task",
            height=36,
            corner_radius=7,
            fg_color=self.ACCENT,
            hover_color=self.ACCENT_HOVER,
            command=self.open_add_task_popup
        ).pack(fill="x", padx=20, pady=(10, 16))

        bottom_row = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        bottom_row.pack(fill="x", padx=30, pady=(0, 18))

        motivation_card = self.create_card(bottom_row, side="left", fill="both", expand=True, padx=(0, 8), pady=0)
        quick_stats = self.create_card(bottom_row, side="left", fill="both", expand=True, padx=(8, 0), pady=0)

        ctk.CTkLabel(motivation_card, text="Daily Motivation", font=("Arial", 15, "bold")).pack(anchor="w", padx=20, pady=(16, 8))
        motivation_body = ctk.CTkFrame(motivation_card, fg_color="transparent")
        motivation_body.pack(fill="x", padx=20, pady=3)
        ctk.CTkLabel(
            motivation_body,
            text="Small actions today,\nbig ripples tomorrow.",
            font=("Arial", 15),
            justify="left"
        ).pack(side="left", anchor="w")
        ctk.CTkLabel(motivation_body, text="", image=self.motivation_wave_image).pack(side="right", padx=8)
        ctk.CTkLabel(
            motivation_card,
            text="Keep pushing forward!",
            font=("Arial", 13),
            text_color=self.MUTED_TEXT
        ).pack(anchor="w", padx=20, pady=(5, 16))

        ctk.CTkLabel(quick_stats, text="Quick Stats", font=("Arial", 15, "bold")).pack(anchor="w", padx=20, pady=(16, 4))
        stats_inner = ctk.CTkFrame(quick_stats, fg_color="transparent")
        stats_inner.pack(fill="both", expand=True, padx=14, pady=(0, 14))
        completion_rate = 0 if len(self.planner.get_tasks()) == 0 else int((completed_tasks / len(self.planner.get_tasks())) * 100)
        self.create_stat_card(stats_inner, "Day Streak", str(self.streak_manager.get_streak()), "#f59e0b", "🔥")
        self.create_stat_card(stats_inner, "Tasks Completed", str(completed_tasks), "#60a5fa", "✓")
        self.create_stat_card(stats_inner, "Task Completion Rate", f"{completion_rate}%", "#c084fc", "◔")
        self.create_stat_card(stats_inner, "Achievements", str(len(self.get_achievements(completed_tasks, completion_rate))), "#fbbf24", "🏆")

    def create_mini_metric(self, parent, icon, label, value):
        card = ctk.CTkFrame(parent, width=130, height=52, fg_color=self.CARD_COLOR, corner_radius=10, border_width=1, border_color=self.BORDER)
        card.pack(side="right", padx=(10, 0))
        card.pack_propagate(False)
        ctk.CTkLabel(card, text=icon, font=("Arial", 18)).pack(side="left", padx=(14, 8))
        text_box = ctk.CTkFrame(card, fg_color="transparent")
        text_box.pack(side="left", fill="both", expand=True)
        ctk.CTkLabel(text_box, text=label, font=("Arial", 11), text_color=self.MUTED_TEXT).pack(anchor="w", pady=(8, 0))
        ctk.CTkLabel(text_box, text=value, font=("Arial", 12, "bold")).pack(anchor="w")

    def create_focus_task_button(self, parent, task):
        check_text = "X" if task.completed else "O"
        ctk.CTkButton(
            parent,
            text=f"{check_text}  {task.title}",
            font=("Arial", 13),
            anchor="w",
            height=32,
            corner_radius=8,
            fg_color=self.TASK_BUTTON,
            hover_color=self.TASK_HOVER,
            command=lambda t=task: self.complete_task_from_home(t)
        ).pack(fill="x", padx=20, pady=4)

    def show_tasks(self):
        self.clear_main()
        self.set_active_page("Tasks")

        self.page_header("My Tasks", action_text="+ Add Task", action_command=self.open_add_task_popup)

        tabs = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        tabs.pack(fill="x", padx=34, pady=(0, 10))
        for name in ["Today", "Upcoming", "Completed"]:
            active = self.task_filter == name
            tab_item = ctk.CTkFrame(tabs, fg_color="transparent", width=110, height=34)
            tab_item.pack(side="left", padx=(0, 12))
            tab_item.pack_propagate(False)
            ctk.CTkButton(
                tab_item,
                text=name,
                width=110,
                height=30,
                corner_radius=0,
                fg_color="transparent",
                text_color="white" if active else self.MUTED_TEXT,
                hover_color=self.TASK_HOVER,
                command=lambda value=name: self.set_task_filter(value)
            ).pack()
            if active:
                ctk.CTkFrame(tab_item, height=2, fg_color="#a855f7").pack(fill="x")

        divider = ctk.CTkFrame(self.main_frame, height=1, fg_color=self.BORDER)
        divider.pack(fill="x", padx=34, pady=(0, 10))

        task_list_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        task_list_frame.pack(fill="both", expand=True, padx=34, pady=(0, 10))

        tasks = self.filtered_tasks()
        if len(tasks) == 0:
            ctk.CTkLabel(
                task_list_frame,
                text=f"No {self.task_filter.lower()} tasks yet.",
                font=("Arial", 15),
                text_color=self.MUTED_TEXT
            ).pack(anchor="w", pady=20)
            return

        for task in tasks:
            self.create_task_row(task_list_frame, task)

    def set_task_filter(self, value):
        self.task_filter = value
        self.show_tasks()

    def create_task_row(self, parent, task):
        task_row = ctk.CTkFrame(parent, corner_radius=9, fg_color=self.CARD_COLOR, height=58)
        task_row.pack(fill="x", pady=6)
        task_row.pack_propagate(False)

        check_text = "X" if task.completed else ""
        ctk.CTkButton(
            task_row,
            text=check_text,
            width=28,
            height=28,
            corner_radius=14,
            fg_color="#2563eb" if task.completed else "transparent",
            border_width=1,
            border_color=self.MUTED_TEXT,
            hover_color=self.TASK_HOVER,
            command=lambda t=task: self.complete_task(t)
        ).pack(side="left", padx=(16, 12), pady=15)

        ctk.CTkLabel(
            task_row,
            text=task.title,
            font=("Arial", 14, "bold"),
            anchor="w"
        ).pack(side="left", fill="x", expand=True, padx=(0, 12))

        difficulty_label = self.get_difficulty_label(task.difficulty)
        ctk.CTkLabel(
            task_row,
            text=difficulty_label,
            font=("Arial", 12, "bold"),
            fg_color=self.get_difficulty_color(difficulty_label),
            text_color="white",
            corner_radius=7,
            width=78,
            height=24
        ).pack(side="left", padx=12)

        ctk.CTkLabel(
            task_row,
            text="⋮",
            font=("Arial", 18, "bold"),
            text_color=self.MUTED_TEXT,
            width=20
        ).pack(side="right", padx=(0, 14))
        ctk.CTkLabel(
            task_row,
            text=self.format_task_time(task),
            font=("Arial", 13),
            text_color=self.MUTED_TEXT,
            width=120,
            anchor="e"
        ).pack(side="right", padx=(12, 8))

    def complete_task(self, task):
        was_completed = task.completed
        task.toggle_completed()
        if task.completed and not was_completed:
            self.streak_manager.update_streak()
        self.refresh_current_page()

    def complete_task_from_home(self, task):
        was_completed = task.completed
        task.toggle_completed()
        if task.completed and not was_completed:
            self.streak_manager.update_streak()
        self.show_home()

    def refresh_current_page(self):
        if self.current_page == "Home":
            self.show_home()
        elif self.current_page == "Tasks":
            self.show_tasks()
        elif self.current_page == "Grades":
            self.show_grades()
        elif self.current_page == "Stats":
            self.show_stats()
        else:
            self.show_settings()

    def open_add_task_popup(self):
        popup = ctk.CTkToplevel(self)
        popup.title("Add Task")
        popup.geometry("400x430")
        popup.configure(fg_color=self.BG_COLOR)
        popup.grab_set()

        ctk.CTkLabel(popup, text="Add New Task", font=("Arial", 22, "bold")).pack(pady=(24, 15))
        title_entry = ctk.CTkEntry(popup, placeholder_text="Task title")
        title_entry.pack(fill="x", padx=30, pady=8)
        description_entry = ctk.CTkEntry(popup, placeholder_text="Description")
        description_entry.pack(fill="x", padx=30, pady=8)
        difficulty_entry = ctk.CTkEntry(popup, placeholder_text="Difficulty 1-10")
        difficulty_entry.pack(fill="x", padx=30, pady=8)
        due_entry = ctk.CTkEntry(popup, placeholder_text="Days until due")
        due_entry.pack(fill="x", padx=30, pady=8)

        message = ctk.CTkLabel(popup, text="", font=("Arial", 12), text_color="#f87171")
        message.pack(pady=(4, 0))

        def save_task():
            title = title_entry.get().strip()
            description = description_entry.get().strip()
            try:
                difficulty = int(difficulty_entry.get())
                days_until_due = int(due_entry.get())
            except ValueError:
                message.configure(text="Difficulty and due date must be numbers.")
                return

            if title == "":
                message.configure(text="Task title is required.")
                return
            if difficulty < 1 or difficulty > 10:
                message.configure(text="Difficulty must be between 1 and 10.")
                return

            self.planner.add_task(Task(title, description, difficulty, days_until_due))
            popup.destroy()
            self.refresh_current_page()

        ctk.CTkButton(
            popup,
            text="Save Task",
            height=40,
            corner_radius=9,
            fg_color=self.ACCENT,
            hover_color=self.ACCENT_HOVER,
            command=save_task
        ).pack(fill="x", padx=30, pady=20)
        popup.bind("<Return>", lambda event: save_task())

    def show_grades(self):
        self.clear_main()
        self.set_active_page("Grades")

        header = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        header.pack(fill="x", padx=34, pady=(22, 14))
        ctk.CTkLabel(header, text="My Grades", font=("Arial", 26, "bold")).pack(side="left")
        ctk.CTkOptionMenu(
            header,
            values=["Current Semester"],
            width=154,
            height=34,
            fg_color=self.CARD_COLOR,
            button_color=self.ACCENT,
            button_hover_color=self.ACCENT_HOVER,
            dropdown_fg_color=self.CARD_COLOR
        ).pack(side="right")

        gpa = self.grade_manager.calculate_gpa()
        content = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=30, pady=(0, 8))

        top_row = ctk.CTkFrame(content, fg_color="transparent")
        top_row.pack(fill="both", expand=True, pady=(0, 12))
        gpa_card = self.create_card(top_row, side="left", fill="both", padx=(0, 10), pady=0)
        table_card = self.create_card(top_row, side="left", fill="both", expand=True, padx=(10, 0), pady=0)

        ctk.CTkLabel(gpa_card, text="GPA Overview", font=("Arial", 15, "bold")).pack(anchor="w", padx=20, pady=(18, 8))
        ring_area = ctk.CTkFrame(gpa_card, width=210, height=210, fg_color="transparent")
        ring_area.pack(padx=28, pady=(0, 8))
        ring_area.pack_propagate(False)
        ctk.CTkLabel(ring_area, text="", image=self.icons.get("gpa_ring")).place(relx=0.5, rely=0.5, anchor="center")
        ctk.CTkLabel(ring_area, text=f"{gpa:.2f}", font=("Arial", 36, "bold"), text_color="white").place(relx=0.5, rely=0.44, anchor="center")
        ctk.CTkLabel(ring_area, text="/4.00", font=("Arial", 16), text_color=self.MUTED_TEXT).place(relx=0.5, rely=0.62, anchor="center")
        ctk.CTkLabel(gpa_card, text="Good job! Keep it up.", font=("Arial", 12), text_color=self.MUTED_TEXT).pack(pady=(0, 18))

        table_header = ctk.CTkFrame(table_card, fg_color="transparent")
        table_header.pack(fill="x", padx=18, pady=(18, 8))
        ctk.CTkLabel(table_header, text="Courses", font=("Arial", 15, "bold")).pack(side="left")
        ctk.CTkLabel(table_header, text="Premium grade tracker", font=("Arial", 11), text_color=self.MUTED_TEXT).pack(side="right")
        self.create_grade_table(table_card)

        summary_frame = ctk.CTkFrame(content, fg_color="transparent")
        summary_frame.pack(fill="x", pady=(0, 8))
        total_credits, quality_points = self.grade_totals()
        self.create_grade_stat_card(summary_frame, "Total Credits", str(total_credits), "book", "#60a5fa", "#172554")
        self.create_grade_stat_card(summary_frame, "Quality Points", f"{quality_points:.1f}", "diamond", "#22d3ee", "#0e2938")
        self.create_grade_stat_card(summary_frame, "GPA", f"{gpa:.2f}", "trophy", "#c084fc", "#25194a")

    def create_grade_stat_card(self, parent, title, value, icon_key, accent_color, bg_color):
        card = ctk.CTkFrame(parent, corner_radius=12, fg_color=bg_color, border_width=1, border_color=self.BORDER)
        card.pack(side="left", expand=True, fill="both", padx=6, pady=4)
        ctk.CTkLabel(card, text="", image=self.icons.get(icon_key)).pack(pady=(12, 2))
        ctk.CTkLabel(card, text=value, font=("Arial", 26, "bold"), text_color=accent_color).pack()
        ctk.CTkLabel(card, text=title, font=("Arial", 11), text_color=self.MUTED_TEXT).pack(pady=(0, 12))

    def create_grade_table(self, parent):
        header = ctk.CTkFrame(parent, fg_color="transparent", height=30)
        header.pack(fill="x", padx=18, pady=(0, 4))
        header.pack_propagate(False)
        widths = [200, 84, 84, 84, 96]
        for text, width, anchor in zip(["Course", "Grade", "Credits", "Points", "Percent"], widths, ["w", "center", "center", "center", "e"]):
            self.create_grade_cell(header, text, width, self.MUTED_TEXT, anchor, bold=True)

        for grade in self.grade_manager.get_grades():
            row = ctk.CTkFrame(parent, fg_color=self.CARD_ALT, corner_radius=8, height=42)
            row.pack(fill="x", padx=18, pady=4)
            row.pack_propagate(False)
            self.create_grade_cell(row, grade.course_name, widths[0], "white", "w", bold=True)
            self.create_grade_badge(row, grade.get_letter_grade(), widths[1])
            self.create_grade_cell(row, str(grade.credits), widths[2], "white", "center")
            self.create_grade_cell(row, f"{grade.get_gpa_points():.1f}", widths[3], "white", "center")
            self.create_grade_cell(row, f"{grade.percent_grade}%", widths[4], "white", "e")

    def create_grade_badge(self, parent, grade_text, width):
        if grade_text in ["A+", "A"]:
            color = "#2563eb" if grade_text == "A" else "#14b8a6"
            text_color = "white"
        elif grade_text.startswith("B"):
            color = "#f59e0b"
            text_color = "white"
        else:
            color = "#475569"
            text_color = "white"
        holder = ctk.CTkFrame(parent, fg_color="transparent", width=width)
        holder.pack(side="left", fill="y")
        holder.pack_propagate(False)
        ctk.CTkLabel(
            holder,
            text=grade_text,
            width=54,
            height=24,
            corner_radius=12,
            fg_color=color,
            text_color=text_color,
            font=("Arial", 12, "bold")
        ).pack(expand=True)

    def create_grade_cell(self, parent, text, width, color, anchor, bold=False):
        ctk.CTkLabel(
            parent,
            text=text,
            width=width,
            font=("Arial", 12, "bold" if bold else "normal"),
            text_color=color,
            anchor=anchor
        ).pack(side="left", fill="y")

    def open_add_grade_popup(self):
        popup = ctk.CTkToplevel(self)
        popup.title("Add Grade")
        popup.geometry("400x370")
        popup.configure(fg_color=self.BG_COLOR)
        popup.grab_set()

        ctk.CTkLabel(popup, text="Add New Grade", font=("Arial", 22, "bold")).pack(pady=(24, 15))
        course_entry = ctk.CTkEntry(popup, placeholder_text="Course name")
        course_entry.pack(fill="x", padx=30, pady=8)
        percent_entry = ctk.CTkEntry(popup, placeholder_text="Percent grade")
        percent_entry.pack(fill="x", padx=30, pady=8)
        credits_entry = ctk.CTkEntry(popup, placeholder_text="Credits")
        credits_entry.pack(fill="x", padx=30, pady=8)
        message = ctk.CTkLabel(popup, text="", font=("Arial", 12), text_color="#f87171")
        message.pack(pady=(4, 0))

        def save_grade():
            course = course_entry.get().strip()
            try:
                percent = int(percent_entry.get())
                credits = int(credits_entry.get())
            except ValueError:
                message.configure(text="Percent and credits must be numbers.")
                return
            if course == "":
                message.configure(text="Course name is required.")
                return
            if percent < 0 or percent > 100 or credits <= 0:
                message.configure(text="Use percent 0-100 and credits above 0.")
                return
            self.grade_manager.add_grade(Grade(course, percent, credits))
            popup.destroy()
            self.show_grades()

        ctk.CTkButton(
            popup,
            text="Save Grade",
            height=40,
            corner_radius=9,
            fg_color=self.ACCENT,
            hover_color=self.ACCENT_HOVER,
            command=save_grade
        ).pack(fill="x", padx=30, pady=20)
        popup.bind("<Return>", lambda event: save_grade())

    def show_stats(self):
        self.clear_main()
        self.set_active_page("Stats")

        self.page_header("My Stats")
        self.sync_progress_tracker()
        completed_tasks = self.progress_tracker.get_tasks_completed()
        total_tasks = len(self.planner.get_tasks())
        ripple_score = self.planner.calculate_total_points()
        completion_rate = 0 if total_tasks == 0 else int((completed_tasks / total_tasks) * 100)

        stats_top = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        stats_top.pack(fill="x", padx=30, pady=(0, 8))
        self.create_stat_card(stats_top, "Day Streak", str(self.streak_manager.get_streak()), "#22c55e", "🔥")
        self.create_stat_card(stats_top, "Tasks Completed", str(completed_tasks), "#60a5fa", "✓")
        self.create_stat_card(stats_top, "Completion Rate", f"{completion_rate}%", "#c084fc", "▲")
        self.create_stat_card(stats_top, "Achievements", str(len(self.get_achievements(completed_tasks, completion_rate))), "#fbbf24", "🏆")

        middle = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        middle.pack(fill="both", expand=True, padx=30, pady=(0, 10))
        progress_card = self.create_card(middle, side="left", fill="both", expand=True, padx=(0, 8), pady=0)
        breakdown_card = self.create_card(middle, side="left", fill="both", expand=True, padx=(8, 0), pady=0)

        ctk.CTkLabel(progress_card, text="Progress Over Time", font=("Arial", 15, "bold")).pack(anchor="w", padx=20, pady=(16, 10))
        self.create_progress_bars(progress_card)

        ctk.CTkLabel(breakdown_card, text="Task Breakdown", font=("Arial", 15, "bold")).pack(anchor="w", padx=20, pady=(16, 10))
        self.create_breakdown(breakdown_card, completed_tasks, total_tasks)

        achievements = self.create_card(self.main_frame, fill="x", padx=30, pady=(0, 18))
        achievement_header = ctk.CTkFrame(achievements, fg_color="transparent")
        achievement_header.pack(fill="x", padx=20, pady=(12, 4))
        ctk.CTkLabel(achievement_header, text="Recent Achievements", font=("Arial", 15, "bold")).pack(side="left")
        ctk.CTkLabel(achievement_header, text="", image=self.trophy_image).pack(side="right")
        badges = ctk.CTkFrame(achievements, fg_color="transparent")
        badges.pack(fill="x", padx=14, pady=(0, 12))
        for text in self.get_achievements(completed_tasks, completion_rate):
            ctk.CTkLabel(
                badges,
                text=self.get_achievement_icon(text) + "  " + text,
                font=("Arial", 12, "bold"),
                fg_color=self.TASK_BUTTON,
                corner_radius=16,
                height=32,
                width=135
            ).pack(side="left", padx=6)

    def create_progress_bars(self, parent):
        tasks = self.planner.get_tasks()
        values = [30, 38, 47, 58, 69, 68, 66, 73, 86, 93, 99]
        if len(tasks) > 0:
            completed = 0
            values = []
            for task in tasks:
                if task.completed:
                    completed += 1
                values.append(30 + int((completed / len(tasks)) * 69))
            while len(values) < 6:
                values.append(values[-1] if values else 30)

        labels = ["Apr 30", "May 5", "May 10", "May 15", "May 20", "May 25"]
        x_values = list(range(len(values)))
        tick_positions = [0, max(1, len(values) // 5), max(2, len(values) // 5 * 2), max(3, len(values) // 5 * 3), max(4, len(values) // 5 * 4), len(values) - 1]

        figure = Figure(figsize=(4.5, 1.9), dpi=100, facecolor=self.CARD_COLOR)
        ax = figure.add_subplot(111)
        ax.set_facecolor(self.CARD_COLOR)
        ax.plot(x_values, values, color="#a855f7", linewidth=2.5, marker="o", markersize=4, markerfacecolor="#a855f7")
        ax.fill_between(x_values, values, color="#6d28d9", alpha=0.35)
        ax.set_ylim(0, 105)
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_xticks(tick_positions)
        ax.set_xticklabels(labels, color=self.MUTED_TEXT, fontsize=7)
        ax.tick_params(axis="y", colors=self.MUTED_TEXT, labelsize=7, length=0)
        ax.tick_params(axis="x", length=0)
        ax.grid(axis="y", color="#263449", linewidth=0.8)
        for spine in ax.spines.values():
            spine.set_visible(False)
        figure.tight_layout(pad=0.6)

        chart = FigureCanvasTkAgg(figure, master=parent)
        chart.draw()
        chart.get_tk_widget().pack(fill="both", expand=True, padx=18, pady=(0, 14))

    def create_breakdown(self, parent, completed_tasks, total_tasks):
        pending = total_tasks - completed_tasks
        rate = 0 if total_tasks == 0 else int((completed_tasks / total_tasks) * 100)
        pending_rate = 0 if total_tasks == 0 else 100 - rate

        body = ctk.CTkFrame(parent, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=20, pady=(0, 16))

        chart_frame = ctk.CTkFrame(body, fg_color="transparent")
        chart_frame.pack(side="left", padx=(0, 18))

        values = [completed_tasks, pending, self.count_overdue_tasks()]
        if sum(values) == 0:
            values = [1, 0, 0]
        figure = Figure(figsize=(1.6, 1.6), dpi=100, facecolor=self.CARD_COLOR)
        ax = figure.add_subplot(111)
        ax.set_facecolor(self.CARD_COLOR)
        ax.pie(
            values,
            colors=["#22c55e", "#fbbf24", "#ef4444"],
            startangle=90,
            counterclock=False,
            wedgeprops={"width": 0.34, "edgecolor": self.CARD_COLOR}
        )
        ax.set_aspect("equal")
        figure.tight_layout(pad=0)
        donut = FigureCanvasTkAgg(figure, master=chart_frame)
        donut.draw()
        donut.get_tk_widget().pack()

        legend = ctk.CTkFrame(body, fg_color="transparent")
        legend.pack(side="left", fill="both", expand=True)
        ctk.CTkLabel(legend, text="", image=self.target_image).pack(anchor="e", pady=(0, 2))

        items = [
            ("Completed", completed_tasks, rate, "#22c55e"),
            ("Pending", pending, pending_rate, "#fbbf24"),
            ("Overdue", self.count_overdue_tasks(), 0, "#ef4444"),
        ]
        for label, count, rate_value, color in items:
            row = ctk.CTkFrame(legend, fg_color="transparent", height=36)
            row.pack(fill="x", pady=4)
            row.pack_propagate(False)
            ctk.CTkLabel(row, text="", width=14, height=14, fg_color=color, corner_radius=7).pack(side="left", padx=(0, 10))
            ctk.CTkLabel(row, text=label, font=("Arial", 13), anchor="w").pack(side="left", fill="x", expand=True)
            ctk.CTkLabel(row, text=f"{count} ({rate_value}%)", font=("Arial", 12), text_color=self.MUTED_TEXT).pack(side="right")

    def show_settings(self):
        self.clear_main()
        self.set_active_page("Settings")
        self.page_header("Settings", "Profile, account, and quick app controls.")

        card = self.create_card(self.main_frame, fill="x", padx=30, pady=(0, 12))
        ctk.CTkLabel(card, text="Account", font=("Arial", 16, "bold")).pack(anchor="w", padx=20, pady=(18, 8))

        account_body = ctk.CTkFrame(card, fg_color="transparent")
        account_body.pack(fill="x", padx=20, pady=(0, 18))

        preview = ctk.CTkFrame(account_body, fg_color="transparent")
        preview.pack(side="left", padx=(0, 24))
        profile_preview = ctk.CTkLabel(preview, text="", image=self.settings_profile_image, width=88, height=88)
        profile_preview.pack(pady=(4, 10))
        upload_hint = ctk.CTkLabel(
            preview,
            text="PNG, JPG, GIF\nMax 2MB",
            font=("Arial", 10),
            text_color=self.MUTED_TEXT,
            justify="center"
        )
        upload_hint.pack(pady=(0, 8))
        ctk.CTkButton(
            preview,
            text="Choose Photo",
            width=120,
            height=32,
            fg_color=self.TASK_BUTTON,
            hover_color=self.TASK_HOVER,
            command=lambda: self.choose_profile_photo(profile_preview)
        ).pack()

        form = ctk.CTkFrame(account_body, fg_color="transparent")
        form.pack(side="left", fill="x", expand=True)
        name_entry = ctk.CTkEntry(form, placeholder_text="Display name")
        name_entry.insert(0, self.account_name)
        name_entry.pack(fill="x", pady=(2, 8))
        tagline_entry = ctk.CTkEntry(form, placeholder_text="Profile tagline")
        tagline_entry.insert(0, self.account_tagline)
        tagline_entry.pack(fill="x", pady=8)
        status_label = ctk.CTkLabel(form, text="", font=("Arial", 12), text_color="#22c55e")
        status_label.pack(anchor="w", pady=(0, 8))

        ctk.CTkButton(
            form,
            text="Save Account",
            width=140,
            height=36,
            fg_color=self.ACCENT,
            hover_color=self.ACCENT_HOVER,
            command=lambda: self.save_account(name_entry, tagline_entry, status_label)
        ).pack(anchor="w")

        actions = self.create_card(self.main_frame, fill="x", padx=30, pady=(0, 12))
        ctk.CTkLabel(actions, text="Actions", font=("Arial", 16, "bold")).pack(anchor="w", padx=20, pady=(18, 10))
        buttons = ctk.CTkFrame(actions, fg_color="transparent")
        buttons.pack(anchor="w", padx=20, pady=(0, 18))
        ctk.CTkButton(
            buttons,
            text="Add Grade",
            width=120,
            fg_color=self.TASK_BUTTON,
            hover_color=self.TASK_HOVER,
            command=self.open_add_grade_popup
        ).pack(side="left", padx=(0, 10))
        ctk.CTkButton(
            buttons,
            text="Reset Streak",
            width=120,
            fg_color=self.TASK_BUTTON,
            hover_color=self.TASK_HOVER,
            command=self.reset_streak
        ).pack(side="left")

        preferences = self.create_card(self.main_frame, fill="x", padx=30, pady=(0, 12))
        ctk.CTkLabel(preferences, text="Preferences", font=("Arial", 16, "bold")).pack(anchor="w", padx=20, pady=(18, 10))
        pref_row = ctk.CTkFrame(preferences, fg_color="transparent")
        pref_row.pack(fill="x", padx=20, pady=(0, 18))
        ctk.CTkSwitch(
            pref_row,
            text="Dark Mode",
            progress_color=self.ACCENT,
            button_color="#ffffff"
        ).pack(side="left", padx=(0, 24))
        ctk.CTkSwitch(
            pref_row,
            text="Notifications",
            progress_color=self.ACCENT,
            button_color="#ffffff"
        ).pack(side="left")

    def choose_profile_photo(self, preview_label=None):
        path = filedialog.askopenfilename(
            title="Choose profile photo",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.webp *.bmp"),
                ("All files", "*.*"),
            ],
        )
        if not path:
            return
        try:
            if Path(path).stat().st_size > 2 * 1024 * 1024:
                return
            self.profile_image_path = path
            self.refresh_account_ui()
            self.save_account_file()
            if preview_label is not None:
                preview_label.configure(image=self.settings_profile_image)
        except Exception:
            self.profile_image_path = None
            self.refresh_account_ui()

    def save_account(self, name_entry, tagline_entry, status_label):
        name = name_entry.get().strip()
        tagline = tagline_entry.get().strip()
        if name == "":
            status_label.configure(text="Name is required.", text_color="#f87171")
            return
        self.account_name = name
        self.account_tagline = tagline if tagline else "Keep going, your ripple matters."
        self.refresh_account_ui()
        self.save_account_file()
        status_label.configure(text="Account updated.", text_color="#22c55e")

    def reset_streak(self):
        self.streak_manager.reset_streak()
        self.show_settings()

    def grade_totals(self):
        total_credits = 0
        quality_points = 0
        for grade in self.grade_manager.get_grades():
            total_credits += grade.credits
            quality_points += grade.get_gpa_points() * grade.credits
        return total_credits, quality_points

    def get_achievements(self, completed_tasks, completion_rate):
        achievements = []
        if self.streak_manager.get_streak() >= 1:
            achievements.append("Day Streak")
        if completed_tasks >= 1:
            achievements.append("Task Starter")
        if self.progress_tracker.get_total_points() >= 50:
            achievements.append("Ripple Builder")
        if completion_rate >= 75:
            achievements.append("Task Master")
        if self.grade_manager.calculate_gpa() >= 3.5:
            achievements.append("Grade Achiever")
        if len(achievements) == 0:
            achievements.append("Keep Building")
        return achievements[:4]

    def get_achievement_icon(self, text):
        icons = {
            "Day Streak": "★",
            "Task Starter": "✓",
            "Ripple Builder": "~",
            "Task Master": "▣",
            "Grade Achiever": "◆",
            "Keep Building": "+",
        }
        return icons.get(text, "★")

    def count_overdue_tasks(self):
        count = 0
        for task in self.planner.get_tasks():
            if not task.completed and task.days_until_due < 0:
                count += 1
        return count

    def sync_progress_tracker(self):
        self.progress_tracker.total_points = 0
        self.progress_tracker.tasks_completed = 0
        for task in self.planner.get_tasks():
            if task.completed:
                self.progress_tracker.add_completed_task(task)

    def format_due(self, task):
        if task.completed:
            return "Done"
        if task.days_until_due < 0:
            return "Overdue"
        if task.days_until_due == 0:
            return "Today"
        if task.days_until_due == 1:
            return "Tomorrow"
        return f"Due in {task.days_until_due} days"

    def format_task_time(self, task):
        if task.completed and self.task_filter == "Completed":
            return "Done"
        title = task.title.lower()
        if "study math" in title:
            return "2:00 PM"
        if "physics" in title:
            return "4:30 PM"
        if "read" in title:
            return "7:00 PM"
        if "workout" in title:
            return "8:30 PM"
        if "review" in title:
            return "--"
        return self.format_due(task)

    def get_difficulty_label(self, difficulty):
        if difficulty >= 8:
            return "High"
        if difficulty >= 5:
            return "Medium"
        return "Low"

    def get_difficulty_color(self, difficulty_label):
        if difficulty_label == "High":
            return "#22c55e"
        if difficulty_label == "Medium":
            return "#f59e0b"
        return "#3b82f6"
