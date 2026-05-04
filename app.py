from backend.rippler_planner import RipplePlanner, Task, Grade, GradeManager, StreakManager, ProgressTracker
from ui import RipplePlannerApp


planner = RipplePlanner()
grade_manager = GradeManager()
streak_manager = StreakManager()
progress_tracker = ProgressTracker()

study_math = Task("Study Math", "Review", 8, 2)
physics_homework = Task("Finish Physics Homework", "Problems 1-20", 6, 1)
read_pages = Task("Read 20 pages", "Book", 4, 7)
workout = Task("Workout", "Gym", 6, 1)
review_notes = Task("Review notes", "Study guide", 3, 5)

study_math.task_completed()
physics_homework.task_completed()

planner.add_task(study_math)
planner.add_task(physics_homework)
planner.add_task(read_pages)
planner.add_task(workout)
planner.add_task(review_notes)

grade_manager.add_grade(Grade("Math", 89, 1))
grade_manager.add_grade(Grade("Physics", 67, 1))
grade_manager.add_grade(Grade("Computer Science", 67, 1))
grade_manager.add_grade(Grade("English", 67, 1))
grade_manager.add_grade(Grade("Ist", 7, 1))

streak_manager.streakCount = 12
streak_manager.longestStreak = 12

app = RipplePlannerApp(planner, grade_manager, streak_manager, progress_tracker)
app.mainloop()
