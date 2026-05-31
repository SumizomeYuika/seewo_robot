# -*- coding: utf-8 -*-

from flask import Flask, request, jsonify
import json
import logging
from logging.handlers import RotatingFileHandler
import os

app = Flask(__name__)

if not os.path.exists('logs'):
    os.mkdir('logs')

file_handler = RotatingFileHandler('logs/web_api.log', maxBytes=10240000, backupCount=10)
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(logging.Formatter(
    '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
))
app.logger.addHandler(file_handler)
app.logger.setLevel(logging.INFO)

app.logger.info('Web API startup')

onebot_messages = []

@app.route('/onebot/v11/webhook', methods=['POST'])
def onebot_webhook():
    try:
        data = request.get_json()
        
        if not data:
            app.logger.warning('Received empty or invalid JSON data')
            return jsonify({'status': 'error', 'message': 'Invalid JSON data'}), 400
        
        app.logger.info(f'Received onebotv11 message: {json.dumps(data, ensure_ascii=False)}')
        
        onebot_messages.append(data)
        
        return jsonify({'status': 'success', 'message': 'Message received'}), 200
    
    except Exception as e:
        app.logger.error(f'Error processing onebotv11 webhook: {str(e)}')
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/onebot/v11/messages', methods=['GET'])
def get_onebot_messages():
    return jsonify({'status': 'success', 'messages': onebot_messages}), 200

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'service': 'seewo-bot-web-api'}), 200

@app.route('/', methods=['GET'])
def index():
    return jsonify({
        'service': 'Seewo 班牌机器人 Web API',
        'version': '1.0.0',
        'endpoints': {
            'onebot_webhook': 'POST /onebot/v11/webhook',
            'get_messages': 'GET /onebot/v11/messages',
            'health': 'GET /health'
        }
    }), 200

def run_api(host='0.0.0.0', port=5000, debug=False):
    app.run(host=host, port=port, debug=debug)

if __name__ == '__main__':
    import sys
    host = '0.0.0.0'
    port = 5000
    debug = False
    
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    if len(sys.argv) > 2:
        host = sys.argv[2]
    if len(sys.argv) > 3 and sys.argv[3] == 'debug':
        debug = True
    
    app.logger.info(f'Starting Web API on {host}:{port}')
    run_api(host=host, port=port, debug=debug)
