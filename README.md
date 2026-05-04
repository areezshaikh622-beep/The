# RipplePlanner

**Competition:** MIST Toronto 2026 Software Design  
**Project Name:** RipplePlanner  
**Theme Connection:** The Might of Small Deeds: Currents of Consequence  
**GitHub Repository:** https://github.com/areezshaikh622-beep/The

## Executive Summary

RipplePlanner is a Python desktop productivity app designed to help students turn small daily actions into long-term progress. The app combines task management, grade tracking, streaks, achievements, statistics, and a Ripple Score system to motivate users to stay consistent with schoolwork, habits, and personal growth.

The problem RipplePlanner solves is that many students struggle with procrastination, poor organization, and a lack of motivation because they do not always see the value of small actions. RipplePlanner helps solve this by making progress visible and rewarding. Every completed task contributes to points, streaks, and progress statistics, showing the user how small deeds can build into meaningful change.

## MIST Theme Connection

RipplePlanner connects directly to the MIST Toronto 2026 theme, **“The Might of Small Deeds: Currents of Consequence.”**

The theme explains that small actions can create large effects over time. RipplePlanner applies this idea through productivity and self-improvement. A single completed task may seem small, but when repeated consistently, it can improve a student’s grades, discipline, habits, and confidence. The Ripple Score represents the idea that every small deed creates a larger ripple of progress.

The project also reflects the Islamic value of consistency. Small good actions, when done regularly, can become powerful over time. RipplePlanner encourages users to build discipline through manageable daily steps instead of relying only on huge bursts of motivation.

## Introduction

RipplePlanner is built for students who want to stay organized, improve their grades, and become more consistent. The app provides a modern dashboard where users can view their tasks, academic progress, streaks, achievements, and overall productivity.

The app is unique because it does not only act as a basic to-do list. Instead, it turns productivity into a progress system. Tasks have points based on difficulty and urgency, and the user can see how completing small responsibilities increases their Ripple Score. This makes the app more motivating and meaningful than a simple checklist.

## Main Features

- Add and manage tasks
- Mark tasks as complete or incomplete
- Calculate task points based on difficulty and urgency
- Track a total Ripple Score
- Track current streak and longest streak
- Display academic grades and averages
- Show statistics and progress visuals
- Include achievement-style progress tracking
- Provide a modern dark-themed dashboard interface
- Use sidebar navigation for Home, Tasks, Grades, Stats, and Settings

## Technical Details

RipplePlanner was developed using Python and Object-Oriented Programming and customtkinter. The app separates the main program, 
user interface, and backend logic into different files to make the project more organized and easier to understand.

### Programming Language and Frameworks

- **Python:** Main programming language
- **CustomTkinter:** Used to create the modern desktop user interface
- **Matplotlib:** Used for charts and visual statistics
- **Pillow:** Used for image and asset support
- **Object-Oriented Programming:** Used to organize tasks, grades, streaks, and progress systems

## Project Structure
```text
The/
├── app.py
├── ui.py
├── backend/
│   └── rippler_planner.py
├── assets/
└── README.md
