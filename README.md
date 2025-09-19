# Smart Task Organizer

## Overview

Smart Task Organizer is a sample project designed to demonstrate how you can use Python to build a lightweight personal productivity assistant.  The application ingests tasks from external sources (for example, Trello, Slack or Google Tasks), analyses the task descriptions with simple natural‑language processing (NLP) heuristics to estimate importance and effort, schedules the tasks based on urgency and due dates, and finally sends reminders through your preferred channel.  A simple command‑line interface displays the current task list along with estimated time requirements and priorities.

This repository is intended as a starting point for your own experiments.  Each component has been structured to be easy to extend or replace with more sophisticated logic.  The included code uses only the Python standard library (with the exception of `python‑dateutil` for flexible date parsing) and therefore has minimal external dependencies.

## Features

* **Task ingestion** – A placeholder function returns a list of example tasks.  In a real implementation you would replace this function with calls to the APIs of your favourite tools (e.g. Trello, Asana, Google Tasks, or Slack).
* **Natural‑language analysis** – Simple heuristics inspect the task description to assign a priority level (high, medium or low), estimate the time required to complete the task based on the number of words, and extract a due date from any date‑like phrases using the `dateutil` parser.
* **Scheduling and prioritisation** – Tasks are ordered primarily by priority and secondarily by due date.  High‑priority tasks with the nearest due dates surface first.
* **Notifications** – A basic notification function prints reminders to the console when tasks are near their due date.  This can be extended to send messages via email, Slack or another channel.
* **Command‑line interface** – The built‑in UI lists tasks along with their priority, due date and estimated effort.  You can easily extend this into a web interface or Slack bot.

## Installation

1. Clone this repository and navigate into the project directory:

   ```bash
   git clone <repository-url>
   cd smart_task_organizer
   ```

2. Create a virtual environment and activate it (recommended):

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application using the `-m` switch so that Python treats the folder as a package.  This ensures that relative imports inside the modules work correctly:

```bash
python3 -m smart_task_organizer.main
```

Upon execution the script will perform the following steps:

1. Fetch tasks using the placeholder ingestion function.
2. Analyse each task to assign a priority, estimate effort and extract due dates.
3. Sort tasks by priority and due date.
4. Display the ordered list of tasks in the console.
5. Send a reminder to the console for any tasks due within the next day.

## Extending the Project

This project is meant to be extended.  Here are some ideas:

* **Integrate with real APIs** – Replace the placeholder `fetch_tasks` function in `task.py` with calls to the APIs of Trello, Asana, Google Tasks or your preferred productivity tool.  You could store API credentials in environment variables or a configuration file.
* **Improve NLP** – The heuristics in `nlp.py` are very simple.  You could integrate a library such as spaCy, use pretrained models to extract entities and intent from task descriptions, or implement your own rule‑based parser.
* **Scheduling algorithms** – Experiment with different scheduling strategies (e.g. the Eisenhower Matrix or weighted scoring systems) or incorporate calendar availability by integrating with Google Calendar.
* **Notification channels** – Expand `notifications.py` to send messages via email, Slack, SMS or push notifications using the appropriate APIs.
* **User interface** – Build a web or desktop UI using frameworks such as Flask, FastAPI or Tkinter.  Alternatively, create a Slack bot that interacts with users via chat.

Feel free to fork this repository and adapt it to your own productivity workflows.  Contributions and suggestions are welcome!
