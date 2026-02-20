@echo off
REM Switch to D: drive
D:
REM Change directory to project folder
cd JAY\Business\Software\Flipcard sticker
REM Activate the virtual environment
call .venv\Scripts\activate.bat
REM Run the Streamlit app
streamlit run app6.py
