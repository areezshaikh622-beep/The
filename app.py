from backend.rippler_planner import RipplePlanner, Task, Grade, GradeManager, StreakManager, ProgressTracker
from ui import RipplePlannerApp


planner = RipplePlanner()

# ADD THESE
planner.add_task(Task("Study Math", "Review", 8, 2))
planner.add_task(Task("Read 20 pages", "Book", 4, 7))
planner.add_task(Task("Workout", "Gym", 6, 1))

app = RipplePlannerApp(planner)
app.mainloop()