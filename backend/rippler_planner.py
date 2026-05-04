
from datetime import date, timedelta

class RipplePlanner:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].task_completed()

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)

    def get_tasks(self):
        return self.tasks
    
    def calculate_total_points(self):
        total = 0

        for task in self.tasks:
            if task.completed:
                total += task.points

            
        return total

    def count_completed_tasks(self):
        count = 0

        for task in self.tasks:
            if task.completed:
                count += 1

        return count


class Task:
    def __init__(self, title, description, difficulty, days_until_due):
        self.title = title
        self.description = description
        self.completed = False
        self.difficulty = difficulty
        self.days_until_due = days_until_due
        self.points = self.calculate_points()

    def task_completed(self):
        self.completed = True

    def mark_not_completed(self):
        self.completed = False

    def toggle_completed(self):
        self.completed = not self.completed

    def calculate_points(self):
        points = 10

        if self.days_until_due <= 3:
            points += 10
        elif self.days_until_due <= 7:
            points += 5

        points += self.difficulty * 2

        return points



class Grade:
    def __init__(self, course_name, percent_grade, credits):
        self.course_name = course_name
        self.percent_grade = percent_grade
        self.credits = credits
                     

    def get_letter_grade(self):
        if self.percent_grade >= 90:
            return "A+"
        elif self.percent_grade >= 85:
            return "A"
        elif self.percent_grade >= 80:
            return "A-"
        elif self.percent_grade >= 77:
            return "B+"
        elif self.percent_grade >= 73:
            return "B"
        elif self.percent_grade >= 70:
            return "B-"
        elif self.percent_grade >= 67:
            return "C+"
        elif self.percent_grade >= 63:
            return "C"
        elif self.percent_grade >= 60:
            return "C-"
        elif self.percent_grade >= 57:
            return "D+"
        elif self.percent_grade >= 53:
            return "D"
        elif self.percent_grade >= 50:
            return "D-"
        else:
            return "F"

    def get_gpa_points(self):
        if self.percent_grade >= 90:
            return 4.0
        elif self.percent_grade >= 85:
            return 4.0
        elif self.percent_grade >= 80:
            return 3.7
        elif self.percent_grade >= 77:
            return 3.3
        elif self.percent_grade >= 73:
            return 3.0
        elif self.percent_grade >= 70:
            return 2.7
        elif self.percent_grade >= 67:
            return 2.3
        elif self.percent_grade >= 63:
            return 2.0
        elif self.percent_grade >= 60:
            return 1.7
        elif self.percent_grade >= 57:
            return 1.3
        elif self.percent_grade >= 53:
            return 1.0
        elif self.percent_grade >= 50:
            return 0.7
        else:
            return 0.0
        
            

        

   
    
  
  
class GradeManager:
    def __init__(self):
        self.grades = []
    
    def add_grade(self, grade):
        self.grades.append(grade)

    def get_grades(self):
        return self.grades

    def calculate_avg_percent(self):
        if len(self.grades) == 0:
            return 0

        total = 0

        for grade in self.grades:
            total += grade.percent_grade

        return total / len(self.grades)

    def calculate_gpa(self):
        if len(self.grades) == 0:
            return 0

        total_quality_points = 0
        total_credits = 0

        for grade in self.grades:
            total_quality_points += grade.get_gpa_points() * grade.credits
            total_credits += grade.credits

        if total_credits == 0:
            return 0

        return total_quality_points / total_credits





class StreakManager:
    def __init__(self):
        self.streakCount = 0
        self.longestStreak = 0
        self.lastCompleted = None

    def update_streak(self):
        today = date.today()

        if self.lastCompleted is None:
            self.streakCount = 1

        elif self.lastCompleted == today:
            return

        elif self.lastCompleted == today - timedelta(days=1):
            self.streakCount += 1

        else:
            self.streakCount = 1

        self.lastCompleted = today

        if self.streakCount > self.longestStreak:
            self.longestStreak = self.streakCount

    def reset_streak(self):
        self.streakCount = 0

    def get_streak(self):
        return self.streakCount
    
    def get_longest_streak(self):
        return self.longestStreak
    

#mist themed class

class ProgressTracker:
    def __init__(self):
        self.total_points = 0
        self.tasks_completed = 0

    def add_completed_task(self, task):
        self.tasks_completed += 1
        self.total_points += task.points

    def calculate_ripple_score(self, streak):
        # basic multiplier
        multiplier = 1 + (streak * 0.1)

        # bonus tiers
        if streak >= 10:
            multiplier += 1
        elif streak >= 5:
            multiplier += 0.5

        return self.total_points * multiplier

    def get_total_points(self):
        return self.total_points

    def get_tasks_completed(self):
        return self.tasks_completed
