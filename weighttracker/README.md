# 💪 Workout Tracker

A simple, local workout tracking application built with Flask.

## Quick Start

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **Open your browser:**
   Go to http://localhost:5000

## Features

- ✅ Log workouts with exercises, sets, reps, and weight
- 📊 Track progress with charts and statistics
- 🎯 Set and manage fitness goals
- 📋 Save and load workout templates
- 💡 Smart exercise suggestions
- 📈 Progress tracking and 1RM calculations

## Data Storage

Your workout data is automatically saved to `workout_data.json` in the same directory. This file contains all your workouts, goals, and templates.

## Usage

1. **Log Workout**: Add exercises and track your sets, reps, and weight
2. **Templates**: Save common workout routines for quick loading
3. **History**: View all your past workouts
4. **Progress**: See charts, statistics, and progress over time
5. **Goals**: Set and track your fitness goals

## Stopping the App

Press `Ctrl+C` in the terminal to stop the application.

## Access from Other Devices

The app runs on `127.0.0.1:5000`, so you can access it from other devices on your network using your computer's IP address (e.g., `http://192.168.1.100:5000`).
