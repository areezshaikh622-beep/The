import customtkinter as ctk
from backend.rippler_planner import StreakManager, Task, GradeManager, Grade

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class RipplePlannerApp(ctk.CTk):
    def __init__(self, planner):
        super().__init__()

        #test data


        self.planner = planner
        self.grade_manager = GradeManager()

        self.grade_manager.add_grade(Grade("Math", 92, 4))
        self.grade_manager.add_grade(Grade("Physics", 85, 4))
        self.grade_manager.add_grade(Grade("English", 78, 3))

        self.title("RipplePlanner")
        self.geometry("1100x700")

        self.sidebar = ctk.CTkFrame(self, width=200)
        self.sidebar.pack(side="left", fill="y")

        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(side="right", expand=True, fill="both")

        self.streak_manager = StreakManager()
        self.create_sidebar()
        self.show_home()
       


    def create_stat_card(self, parent, title, value):
        card = ctk.CTkFrame(parent, corner_radius=15, fg_color="#1e293b")  # darker card
        card.pack(side="left", expand=True, fill="both", padx=10, pady=10)

        # title (small)
        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 12),
            text_color="#94a3b8"  # grey
        ).pack(anchor="w", padx=15, pady=(12, 2))

        # value (big)
        ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 18, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=15, pady=(0, 12))



    def create_sidebar(self):
        ctk.CTkLabel(
            self.sidebar,
            text="RipplePlanner",
            font=("Arial", 18)
        ).pack(pady=20)

        ctk.CTkButton(self.sidebar, text="Home", command=self.show_home).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="Tasks", command=self.show_tasks).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="Grades", command=self.show_grades).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="Stats", command=self.show_stats).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="Settings").pack(pady=10)

    def clear_main(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_main()



        ripple_score = self.planner.calculate_total_points()

        ctk.CTkLabel(
            self.main_frame,
            text="Good evening, Areez",
            font=("Arial", 26, "bold")
        ).pack(anchor="w", padx=30, pady=(30, 5))

        ctk.CTkLabel(
            self.main_frame,
            text="Keep building your ripple",
            font=("Arial", 15)
        ).pack(anchor="w", padx=30, pady=(0, 20))

        top_cards = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        top_cards.pack(fill="x", padx=30, pady=(5, 10))

        bottom_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        bottom_frame.pack(fill="x", padx=30, pady=(5, 20))

        # LEFT: Motivation
        motivation_card = ctk.CTkFrame(bottom_frame, corner_radius=15, fg_color="#1e293b")
        motivation_card.pack(side="left", fill="both", expand=True, padx=(0, 10))

        ctk.CTkLabel(
            motivation_card,
            text="Daily Motivation",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", padx=20, pady=(15, 5))

        ctk.CTkLabel(
            motivation_card,
            text="Small actions today,\nbig ripples tomorrow.",
            font=("Arial", 14)
        ).pack(anchor="w", padx=20, pady=5)

        ctk.CTkLabel(
            motivation_card,
            text="🌊 Keep pushing forward!",
            font=("Arial", 13),
            text_color="#94a3b8"
        ).pack(anchor="w", padx=20, pady=(0, 15))


        # RIGHT: Quick Stats
        quick_stats = ctk.CTkFrame(bottom_frame, fg_color="transparent")
        quick_stats.pack(side="left", fill="both", expand=True, padx=(10, 0))

        completed_tasks = self.planner.count_completed_tasks()
        total_tasks = len(self.planner.get_tasks())
        ripple_score = self.planner.calculate_total_points()

        self.create_stat_card(quick_stats, "🔥 Streak", str(self.streak_manager.get_streak()))
        self.create_stat_card(quick_stats, "✅ Tasks", str(completed_tasks))
        self.create_stat_card(quick_stats, "🌊 Score", str(ripple_score))


        ripple_card = ctk.CTkFrame(top_cards, corner_radius=15, fg_color="#1e293b")
        ripple_card.pack(side="left", fill="both", expand=True, padx=(0, 10), pady=10)

        focus_card = ctk.CTkFrame(top_cards, corner_radius=15, fg_color="#1e293b")
        focus_card.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)


        ctk.CTkLabel(
            ripple_card, 
            text=f"Streak: {self.streak_manager.get_streak()} days", 
            font=("Arial", 14)
        ).pack(pady=5)


        ctk.CTkLabel(
            ripple_card,
            text="Ripple Score",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", padx=20, pady=(15, 5))

        score_circle = ctk.CTkFrame(
            ripple_card,
            width=150,
            height=150,
            corner_radius=75,
            fg_color="#312e81"
        )
        score_circle.pack(pady=15)
        score_circle.pack_propagate(False)

        ctk.CTkLabel(
            score_circle,
            text=str(ripple_score),
            font=("Arial", 36, "bold")
        ).pack(expand=True)

        ctk.CTkLabel(
            ripple_card,
            text="/1000",
            font=("Arial", 14),
            text_color="#94a3b8"
        ).pack()

        ctk.CTkLabel(
            ripple_card,
            text=f"Streak: {self.streak_manager.get_streak()} days",
            font=("Arial", 14)
        ).pack(pady=(5, 15))

        focus_card = ctk.CTkFrame(top_cards, corner_radius=15)
        focus_card.pack(side="left", expand=True, fill="both", padx=(10, 0), pady=10)

        ctk.CTkLabel(
            focus_card,
            text="Today's Focus",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", padx=20, pady=(15, 10))

        for task in self.planner.get_tasks():
            check_text = "✓" if task.completed else "○"

            task_button = ctk.CTkButton(
                focus_card,
                text=f"{check_text} {task.title}",
                font=("Arial", 14),
                anchor="w",
                height=36,
                corner_radius=10,
                fg_color="#334155",
                hover_color="#475569",
                command=lambda t=task: self.complete_task_from_home(t)
            ).pack(fill="x", padx=20, pady=5)

        ctk.CTkButton(
            focus_card,
            text="+ Add Task",
            height=38,
            corner_radius=10,
            command=self.open_add_task_popup
        ).pack(fill="x", padx=20, pady=(15, 20))

    def show_tasks(self):
        self.clear_main()

        title = ctk.CTkLabel(
            self.main_frame,
            text="My Tasks",
            font=("Arial", 26, "bold")
        )
        title.pack(anchor="w", padx=30, pady=(30, 20))

        task_list_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        task_list_frame.pack(fill="both", expand=True, padx=30, pady=10)

        for task in self.planner.get_tasks():
            task_row = ctk.CTkFrame(
                task_list_frame, 
                corner_radius=12,
                fg_color="#1e293b",
                height=55
            )

            task_row.pack(fill="x", pady=8)
            task_row.pack_propagate(False)

            check_text = "✓" if task.completed else "○"

            ctk.CTkButton(
                task_row,
                text=check_text,
                width=35,
                height=35,
                corner_radius=18,
                command=lambda t=task: self.complete_task(t)
            ).pack(side="left", padx=15, pady=15)

            ctk.CTkLabel(
                task_row,
                text=task.title,
                font=("Arial", 15, "bold"),
                width=220,
                anchor="w"
            ).pack(side="left", padx=10)

            difficulty_label = self.get_difficulty_label(task.difficulty)

            # color mapping
            if difficulty_label == "High":
                color = "#22c55e"   # green
            elif difficulty_label == "Medium":
                color = "#f59e0b"   # orange
            else:
                color = "#3b82f6"   # blue

            ctk.CTkLabel(
                task_row,
                text=difficulty_label,
                font=("Arial", 12, "bold"),
                fg_color=color,
                text_color="black",
                corner_radius=8,
                width=80,
                height=25
            ).pack(side="left", padx=15)

            ctk.CTkLabel(
                task_row,
                text=f"Due in {task.days_until_due} days",
                font=("Arial", 13),
                width=120,
                anchor="e"
            ).pack(side="right", padx=20)

    def complete_task(self, task):
        task.toggle_completed()

        if task.completed:
            self.streak_manager.update_streak()

        self.show_tasks()
        self.show_home()
    
    def complete_task_from_home(self, task):
        task.toggle_completed()
        
        if task.completed:
            self.streak_manager.update_streak()

        self.show_home()

    def open_add_task_popup(self):
        popup = ctk.CTkToplevel(self)
        popup.title("Add Task")
        popup.geometry("400x400")
        popup.grab_set()

        ctk.CTkLabel(
            popup,
            text="Add New Task",
            font=("Arial", 22, "bold")
        ).pack(pady=(25, 15))


        title_entry = ctk.CTkEntry(popup, placeholder_text="Task title")
        title_entry.pack(fill="x", padx=30, pady=8)

        description_entry = ctk.CTkEntry(popup, placeholder_text="Description")
        description_entry.pack(fill="x", padx=30, pady=8)

        difficulty_entry = ctk.CTkEntry(popup, placeholder_text="Difficulty 1-10")
        difficulty_entry.pack(fill="x", padx=30, pady=8)

        due_entry = ctk.CTkEntry(popup, placeholder_text="Days until due")
        due_entry.pack(fill="x", padx=30, pady=8)

        def save_task():
            title = title_entry.get()
            description = description_entry.get()
            difficulty = int(difficulty_entry.get())
            days_until_due = int(due_entry.get())

            new_task = Task(title, description, difficulty, days_until_due)
            self.planner.add_task(new_task)

            popup.destroy()
            self.show_home()

        ctk.CTkButton(
            popup,
            text="Save Task",
            height=40,
            corner_radius=10,
            command=save_task
        ).pack(fill="x", padx=30, pady=25)

        popup.bind("<Return>", lambda event: save_task())

    def get_difficulty_label(self, difficulty):
        if difficulty >= 8:
            return "High"
        elif difficulty >= 5:
            return "Medium"
        else:
            return "Low"
        
    def show_grades(self):
       
        self.clear_main()

        ctk.CTkLabel(
            self.main_frame,
            text="My Grades",
            font=("Arial", 26, "bold")
        ).pack(anchor="w", padx=30, pady=(30, 20))

        # GPA CARD
        gpa = self.grade_manager.calculate_gpa()

        gpa_card = ctk.CTkFrame(self.main_frame, corner_radius=15, fg_color="#1e293b")
        gpa_card.pack(fill="x", padx=30, pady=10)

        ctk.CTkLabel(
            gpa_card,
            text="GPA",
            font=("Arial", 16)
        ).pack(anchor="w", padx=20, pady=(10, 0))

        ctk.CTkLabel(
            gpa_card,
            text=f"{gpa:.2f}",
            font=("Arial", 30, "bold")
        ).pack(anchor="w", padx=20, pady=(0, 10))

        # GRADES LIST
        grades_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        grades_frame.pack(fill="both", expand=True, padx=30, pady=10)

        for grade in self.grade_manager.get_grades():
            card = ctk.CTkFrame(grades_frame, corner_radius=12, fg_color="#1e293b")
            card.pack(fill="x", pady=8)

            ctk.CTkLabel(
                card,
                text=f"Credits: {grade.credits}",
                font=("Arial", 14)
            ).pack(side="left", padx=30)

            ctk.CTkLabel(
                card,
                text=f"Points: {grade.get_gpa_points()}",
                font=("Arial", 14)
            ).pack(side="left", padx=30)

            ctk.CTkLabel(
                card,
                text=grade.course_name,
                font=("Arial", 16, "bold")
            ).pack(side="left", padx=20, pady=15)

            ctk.CTkLabel(
                card,
                text=grade.get_letter_grade(),
                font=("Arial", 14)
            ).pack(side="left", padx=20)

            ctk.CTkLabel(
                card,
                text=f"{grade.percent_grade}%",
                font=("Arial", 14)
            ).pack(side="right", padx=20)

        summary_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        summary_frame.pack(fill="x", padx=30, pady=15)

        total_credits = 0
        quality_points = 0

        for grade in self.grade_manager.get_grades():
            total_credits += grade.credits
            quality_points += grade.get_gpa_points() * grade.credits


        self.create_stat_card(summary_frame, "Total Credits", str(total_credits))
        self.create_stat_card(summary_frame, "Quality Points", f"{quality_points:.1f}")
        self.create_stat_card(summary_frame, "GPA", f"{self.grade_manager.calculate_gpa():.2f}")



    def show_stats(self):
        self.clear_main()

        ctk.CTkLabel(self.main_frame, text="My Stats", font=("Arial", 26, "bold")).pack(anchor="w", padx=30, pady=(30, 20))

        stats_top = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        stats_top.pack(fill="x", padx=30, pady=10)

        completed_tasks = self.planner.count_completed_tasks()
        total_tasks = len(self.planner.get_tasks())
        ripple_score = self.planner.calculate_total_points()

        if total_tasks == 0:
            completion_rate = 0
        else:
            completion_rate = int((completed_tasks / total_tasks) * 100)



        self.create_stat_card(
        stats_top,
        "🔥 Day Streak",
        str(self.streak_manager.get_streak())
        )

        self.create_stat_card(
            stats_top,
            "✅ Tasks Completed",
            str(completed_tasks)
        )

        self.create_stat_card(
            stats_top,
            "📈 Completion Rate",
            f"{completion_rate}%"
        )

        self.create_stat_card(
            stats_top,
            "🌊 Ripple Score",
            str(ripple_score)
        )


        breakdown_card = ctk.CTkFrame(self.main_frame, corner_radius=15, fg_color="#1e293b")
        breakdown_card.pack(fill="x", padx=30, pady=15)


        ctk.CTkLabel(
            breakdown_card,
            text="Task Breakdown",
            font=("Arial", 18, "bold")
        ).pack(anchor="w", padx=20, pady=(15, 10))

        ctk.CTkLabel(
            breakdown_card,
            text=f"Completed: {completed_tasks}",
            font=("Arial", 15)
        ).pack(anchor="w", padx=20, pady=5)

        ctk.CTkLabel(
            breakdown_card,
            text=f"Pending: {total_tasks - completed_tasks}",
            font=("Arial", 15)
        ).pack(anchor="w", padx=20, pady=5)

        ctk.CTkLabel(
            breakdown_card,
            text=f"Total Tasks: {total_tasks}",
            font=("Arial", 15)
        ).pack(anchor="w", padx=20, pady=(5, 15))