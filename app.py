from backend.rippler_planner import RipplePlanner, Task, Grade, GradeManager, StreakManager, ProgressTracker
from ui import RipplePlannerApp


planner = RipplePlanner()
grade_manager = GradeManager()
streak_manager = StreakManager()
progress_tracker = ProgressTracker()



grade_manager.add_grade(Grade("Math", 89, 1))
grade_manager.add_grade(Grade("Physics", 67, 1))
grade_manager.add_grade(Grade("Computer Science", 67, 1))
grade_manager.add_grade(Grade("English", 67, 1))
grade_manager.add_grade(Grade("Ist", 7, 1))

streak_manager.streakCount = 12
streak_manager.longestStreak = 12

app = RipplePlannerApp(planner, grade_manager, streak_manager, progress_tracker)
app.mainloop()
