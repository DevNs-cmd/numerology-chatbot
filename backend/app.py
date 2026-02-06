from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
from llm_model import HybridNumerologyExpert
from numerology_engine import AdvancedNumerologyCalculator
from subscription_manager import AdvancedSubscriptionManager
import os

app = Flask(__name__)
app.secret_key = 'numerology-ml-secret-2024'
CORS(app, supports_credentials=True)

# Initialize advanced components
print("🚀 Initializing Advanced Numerology Chatbot with Expert System...")

try:
    numerology_expert = HybridNumerologyExpert()
    numerology_calculator = AdvancedNumerologyCalculator()
    subscription_manager = AdvancedSubscriptionManager()
    print("✅ Numerology Expert System initialized successfully!")
except Exception as e:
    print(f"❌ Initialization error: {e}")
    raise

@app.route('/api/v1/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy', 
        'timestamp': datetime.now().isoformat(),
        'version': '2.0.0',
        'features': ['ml-powered', 'hybrid-system', 'advanced-calculations']
    })

@app.route('/api/v1/chat', methods=['POST'])
def chat_endpoint():
    try:
        data = request.get_json()
        user_id = data.get('user_id') or f"user_{datetime.now().timestamp()}"
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({'error': 'Empty message'}), 400
        
        # Check subscription
        subscription_status = subscription_manager.check_subscription(user_id)
        FREE_LIMIT = 6
        
        if not subscription_status['subscribed'] and subscription_status['messages_used'] >= FREE_LIMIT:
            return jsonify({
                'response': '🔮 You have used all free messages! Subscribe for unlimited ML-powered numerology insights.',
                'limit_reached': True,
                'premium_offer': True
            })
        
        # Get user context
        user_data = subscription_manager.get_user_data(user_id)
        
        # Generate ML-powered response
        response = numerology_expert.process_query(message, user_data)
        
        # Record usage
        subscription_manager.record_message(user_id)
        current_status = subscription_manager.check_subscription(user_id)
        
        return jsonify({
            'response': response,
            'messages_used': current_status['messages_used'],
            'remaining_messages': max(0, FREE_LIMIT - current_status['messages_used']),
            'user_id': user_id,
            'model_type': 'hybrid-ml-system',
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': f'Chat error: {str(e)}'}), 500

@app.route('/api/v1/calculate/life-path', methods=['POST'])
def calculate_life_path():
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        birth_date = data.get('birth_date', '')
        
        if not birth_date:
            return jsonify({'error': 'Birth date required'}), 400
        
        result = numerology_calculator.calculate_life_path(birth_date)
        
        if user_id and 'life_path_number' in result:
            subscription_manager.update_user_data(user_id, {
                'life_path_number': result['life_path_number'],
                'birth_date': birth_date,
                'last_calculation': datetime.now().isoformat()
            })
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': f'Calculation error: {str(e)}'}), 500

@app.route('/api/v1/train', methods=['POST'])
def train_model():
    """Endpoint to trigger model training"""
    try:
        # This would typically be an admin endpoint
        # For now, return training status
        return jsonify({
            'status': 'training_requires_separate_script',
            'message': 'Run models/train_model.py to train the model'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/v1/model/status', methods=['GET'])
def model_status():
    """Check model status"""
    return jsonify({
        'model_loaded': True,
        'model_type': 'TensorFlow LSTM with Attention',
        'training_data_points': '50+ numerology examples',
        'capabilities': ['life_path_analysis', 'compatibility', 'general_numerology']
    })

if __name__ == '__main__':
    print("🤖 Starting ML-Powered Numerology Chatbot on port 5000...")
    print("🔮 Features: TensorFlow LSTM, Attention Mechanism, Hybrid AI System")
    app.run(host='0.0.0.0', port=5000, debug=True)
