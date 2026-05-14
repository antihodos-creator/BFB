from flask import Flask, render_template, request, redirect, url_for
from src.utils import load_config, save_config, get_stats
import threading
import asyncio
import os

app = Flask(__name__, template_folder='src/templates')

# Global state for the bot loop
bot_thread = None
stop_event = threading.Event()

@app.route('/')
def index():
    config = load_config()
    stats = get_stats()
    message = request.args.get('message', '')
    return render_template('index.html', config=config, stats=stats, message=message)

@app.route('/save_settings', methods=['POST'])
def save_settings():
    config = load_config()
    config['api_id'] = request.form.get('api_id')
    config['api_hash'] = request.form.get('api_hash')
    config['phone'] = request.form.get('phone')
    config['channel_id'] = request.form.get('channel_id')
    config['min_profit'] = float(request.form.get('min_profit', 35.0))
    config['min_confidence'] = float(request.form.get('min_confidence', 70.0))
    save_config(config)
    return redirect(url_for('index', message='Settings saved.'))

@app.route('/stats')
def stats():
    config = load_config()
    stats = get_stats()
    return render_template('index.html', config=config, stats=stats)

@app.route('/toggle_bot', methods=['POST'])
def toggle_bot():
    config = load_config()
    config['is_running'] = not config.get('is_running', False)
    save_config(config)
    return redirect(url_for('index', message='Bot status toggled.'))

@app.route('/request_code', methods=['POST'])
def request_code():
    config = load_config()
    config['api_id'] = request.form.get('api_id')
    config['api_hash'] = request.form.get('api_hash')
    config['phone'] = request.form.get('phone')
    config['auth_command'] = 'send_code'
    save_config(config)
    return redirect(url_for('index', message='Code request sent to bot loop.'))

@app.route('/verify_code', methods=['POST'])
def verify_code():
    config = load_config()
    config['pending_code'] = request.form.get('code')
    config['pending_password'] = request.form.get('password')
    config['auth_command'] = 'verify_code'
    save_config(config)
    return redirect(url_for('index', message='Verification request sent to bot loop.'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
