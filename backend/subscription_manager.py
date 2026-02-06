import sqlite3
import json
from datetime import datetime, timedelta
from typing import Dict
import os

class AdvancedSubscriptionManager:
    """Advanced subscription management with SQLite"""
    
    def __init__(self, db_path: str = "../database/users.db"):
        self.db_path = db_path
        self._initialize_database()
    
    def _initialize_database(self):
        """Initialize database tables"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id TEXT PRIMARY KEY,
                user_data TEXT DEFAULT '{}',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_active TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS subscriptions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                plan_type TEXT,
                start_date TIMESTAMP,
                end_date TIMESTAMP,
                status TEXT DEFAULT 'active',
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def get_user_data(self, user_id: str) -> Dict:
        """Get user data from database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute(
            'SELECT user_data FROM users WHERE user_id = ?',
            (user_id,)
        )
        
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return json.loads(result[0])
        else:
            # Create new user
            self._create_user(user_id)
            return {
                'messages_used': 0,
                'created_at': datetime.now().isoformat(),
                'subscription_status': 'free'
            }
    
    def _create_user(self, user_id: str):
        """Create new user record"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO users (user_id, user_data) 
            VALUES (?, ?)
        ''', (user_id, json.dumps({
            'messages_used': 0,
            'created_at': datetime.now().isoformat(),
            'subscription_status': 'free'
        })))
        
        conn.commit()
        conn.close()
    
    def update_user_data(self, user_id: str, updates: Dict):
        """Update user data"""
        current_data = self.get_user_data(user_id)
        current_data.update(updates)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE users 
            SET user_data = ?, last_active = CURRENT_TIMESTAMP
            WHERE user_id = ?
        ''', (json.dumps(current_data), user_id))
        
        conn.commit()
        conn.close()
    
    def check_subscription(self, user_id: str) -> Dict:
        """Check subscription status"""
        user_data = self.get_user_data(user_id)
        messages_used = user_data.get('messages_used', 0)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT plan_type, end_date 
            FROM subscriptions 
            WHERE user_id = ? AND status = 'active' AND end_date > CURRENT_TIMESTAMP
        ''', (user_id,))
        
        subscription = cursor.fetchone()
        conn.close()
        
        FREE_LIMIT = 6
        
        if subscription:
            plan_type, end_date = subscription
            return {
                'subscribed': True,
                'plan_type': plan_type,
                'messages_used': messages_used,
                'free_limit': FREE_LIMIT,
                'expires': end_date
            }
        else:
            return {
                'subscribed': False,
                'messages_used': messages_used,
                'free_limit': FREE_LIMIT,
                'remaining_messages': max(0, FREE_LIMIT - messages_used)
            }
    
    def record_message(self, user_id: str):
        """Record message usage"""
        user_data = self.get_user_data(user_id)
        user_data['messages_used'] = user_data.get('messages_used', 0) + 1
        
        self.update_user_data(user_id, {
            'messages_used': user_data['messages_used'],
            'last_message': datetime.now().isoformat()
        })
    
    def activate_subscription(self, user_id: str, plan_type: str) -> bool:
        """Activate subscription"""
        try:
            # Validate plan type
            valid_plans = ['basic', 'premium', 'enterprise']
            if plan_type not in valid_plans:
                return False
            
            # Calculate subscription period (30 days)
            start_date = datetime.now()
            end_date = start_date + timedelta(days=30)
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Deactivate existing subscriptions
            cursor.execute('''
                UPDATE subscriptions 
                SET status = 'expired' 
                WHERE user_id = ? AND status = 'active'
            ''', (user_id,))
            
            # Create new subscription
            cursor.execute('''
                INSERT INTO subscriptions 
                (user_id, plan_type, start_date, end_date) 
                VALUES (?, ?, ?, ?)
            ''', (user_id, plan_type, start_date.isoformat(), end_date.isoformat()))
            
            conn.commit()
            conn.close()
            
            # Update user data
            self.update_user_data(user_id, {
                'subscription_activated': datetime.now().isoformat(),
                'current_plan': plan_type,
                'subscription_status': 'premium'
            })
            
            return True
            
        except Exception as e:
            print(f"Subscription error: {e}")
            return False
