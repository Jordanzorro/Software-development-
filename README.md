# Workshop Quiz & Task Tracker

A simple Python application for a mechanical workshop:
- A quiz game on machine-safety and tools.
- A maintenance task logger for machines.

## Features
- Ask quiz questions and record scores.
- Log maintenance tasks with machine name, date, description.
- View past quiz scores and task history.

## Installation
```bash
git clone https://github.com/Jordanzorro/Software-development-.git
cd /d/SRH study/sem 2/SoftwareDevelopmentProject\Software-development-
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
1. Run the application:
   ```bash
   python src/main.py
   ```
2. Choose an option:
   - `1` → Take Quiz  
   - `2` → View Quiz History  
   - `3` → Log Maintenance Task  
   - `4` → View Recent Tasks  
   - `5` → Exit  
3. Data is automatically saved in:
   - `quiz_results.db` → quiz scores  
   - `tasks.db` → maintenance records

## Project Structure
- `data/`: question data file (`questions.json`)
- `src/quiz.py`: quiz game logic  
- `src/tasks.py`: maintenance task logger logic  
- `src/main.py`: entry point  
- `docs/usage.md`: usage instructions and screenshots (if any)

## License  
You are free to use, modify, and distribute this software with proper credit.