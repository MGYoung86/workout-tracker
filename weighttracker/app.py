from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

# Data file path
DATA_FILE = 'workout_data.json'

def load_data():
    """Load workout data from JSON file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {'workouts': [], 'goals': [], 'templates': []}

def save_data(data):
    """Save workout data to JSON file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.route('/')
def index():
    """Main workout tracker page"""
    return render_template('index.html')

@app.route('/api/workouts', methods=['GET', 'POST'])
def workouts():
    """Handle workout data"""
    data = load_data()
    
    if request.method == 'POST':
        workout_data = request.json
        workout_data['id'] = int(datetime.now().timestamp() * 1000)
        data['workouts'].append(workout_data)
        save_data(data)
        return jsonify({'success': True})
    
    return jsonify(data['workouts'])

@app.route('/api/goals', methods=['GET', 'POST'])
def goals():
    """Handle goals data"""
    data = load_data()
    
    if request.method == 'POST':
        goals_data = request.json
        data['goals'] = goals_data
        save_data(data)
        return jsonify({'success': True})
    
    return jsonify(data['goals'])

@app.route('/api/templates', methods=['GET', 'POST'])
def templates():
    """Handle templates data"""
    data = load_data()
    
    if request.method == 'POST':
        templates_data = request.json
        data['templates'] = templates_data
        save_data(data)
        return jsonify({'success': True})
    
    return jsonify(data['templates'])

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=port, debug=False)
