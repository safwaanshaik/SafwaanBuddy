"""
Predictive Intelligence System for SafwaanBuddy ULTIMATE
Advanced prediction, forecasting, and proactive assistance
"""
import logging
import numpy as np
from typing import Dict, List, Optional, Tuple, Any
from datetime import datetime, timedelta
from collections import defaultdict, deque
import json

logger = logging.getLogger('SafwaanBuddy.PredictiveIntelligence')


class PredictiveIntelligenceEngine:
    """Advanced predictive intelligence with forecasting"""
    
    def __init__(self, db_manager, pattern_engine):
        self.db = db_manager
        self.pattern_engine = pattern_engine
        
        # Prediction models
        self.user_behavior_model = UserBehaviorPredictor()
        self.task_predictor = TaskPredictor()
        self.need_anticipator = NeedAnticipator()
        self.trend_forecaster = TrendForecaster()
        
        # Prediction history
        self.predictions = deque(maxlen=100)
        self.accuracy_tracker = AccuracyTracker()
        
        # Learning parameters
        self.confidence_threshold = 0.7
        self.prediction_horizon = timedelta(hours=24)
        
        logger.info("[OK] Predictive intelligence engine initialized")
    
    def predict_next_action(self, context: Dict) -> Dict:
        """
        Predict user's next likely action
        
        Args:
            context: Current context information
            
        Returns:
            Prediction with confidence and suggestions
        """
        try:
            # Get user behavior patterns
            behavior_patterns = self.user_behavior_model.get_patterns(context)
            
            # Analyze current state
            current_state = self._analyze_current_state(context)
            
            # Generate predictions
            predictions = []
            
            # Time-based predictions
            time_prediction = self._predict_by_time(context)
            if time_prediction:
                predictions.append(time_prediction)
            
            # Pattern-based predictions
            pattern_prediction = self._predict_by_pattern(behavior_patterns)
            if pattern_prediction:
                predictions.append(pattern_prediction)
            
            # Context-based predictions
            context_prediction = self._predict_by_context(current_state)
            if context_prediction:
                predictions.append(context_prediction)
            
            # Combine and rank predictions
            best_prediction = self._rank_predictions(predictions)
            
            # Store prediction for accuracy tracking
            self.predictions.append({
                'timestamp': datetime.now(),
                'prediction': best_prediction,
                'context': context
            })
            
            logger.info(f"[OK] Predicted action: {best_prediction.get('action')} (confidence: {best_prediction.get('confidence')})")
            
            return best_prediction
            
        except Exception as e:
            logger.error(f"[ERROR] Prediction failed: {e}")
            return {'action': 'unknown', 'confidence': 0.0}
    
    def _analyze_current_state(self, context: Dict) -> Dict:
        """Analyze current state for prediction"""
        return {
            'time_of_day': datetime.now().hour,
            'day_of_week': datetime.now().weekday(),
            'recent_actions': context.get('recent_actions', []),
            'active_tasks': context.get('active_tasks', []),
            'user_mood': context.get('sentiment', 'neutral')
        }
    
    def _predict_by_time(self, context: Dict) -> Optional[Dict]:
        """Predict based on time patterns"""
        hour = datetime.now().hour
        day = datetime.now().weekday()
        
        # Get historical actions at this time
        historical = self.db.get_actions_by_time(hour, day)
        
        if not historical:
            return None
        
        # Find most common action
        action_counts = defaultdict(int)
        for action in historical:
            action_counts[action['type']] += 1
        
        if not action_counts:
            return None
        
        most_common = max(action_counts.items(), key=lambda x: x[1])
        confidence = most_common[1] / len(historical)
        
        return {
            'action': most_common[0],
            'confidence': confidence,
            'reason': 'time_pattern',
            'details': f"Usually done at {hour}:00"
        }
    
    def _predict_by_pattern(self, patterns: List[Dict]) -> Optional[Dict]:
        """Predict based on behavior patterns"""
        if not patterns:
            return None
        
        # Get strongest pattern
        strongest = max(patterns, key=lambda p: p.get('strength', 0))
        
        if strongest.get('strength', 0) < self.confidence_threshold:
            return None
        
        return {
            'action': strongest.get('next_action'),
            'confidence': strongest.get('strength'),
            'reason': 'behavior_pattern',
            'details': strongest.get('description')
        }
    
    def _predict_by_context(self, state: Dict) -> Optional[Dict]:
        """Predict based on current context"""
        # Context-based rules
        predictions = []
        
        # Morning routine
        if 6 <= state['time_of_day'] < 9:
            predictions.append({
                'action': 'check_schedule',
                'confidence': 0.8,
                'reason': 'morning_routine'
            })
        
        # Work hours
        if 9 <= state['time_of_day'] < 17 and state['day_of_week'] < 5:
            predictions.append({
                'action': 'work_tasks',
                'confidence': 0.7,
                'reason': 'work_hours'
            })
        
        # Evening
        if 18 <= state['time_of_day'] < 22:
            predictions.append({
                'action': 'relaxation',
                'confidence': 0.6,
                'reason': 'evening_time'
            })
        
        return predictions[0] if predictions else None
    
    def _rank_predictions(self, predictions: List[Dict]) -> Dict:
        """Rank and select best prediction"""
        if not predictions:
            return {'action': 'unknown', 'confidence': 0.0}
        
        # Sort by confidence
        sorted_predictions = sorted(predictions, key=lambda p: p.get('confidence', 0), reverse=True)
        
        return sorted_predictions[0]
    
    def anticipate_needs(self, context: Dict) -> List[Dict]:
        """
        Anticipate user needs before they ask
        
        Args:
            context: Current context
            
        Returns:
            List of anticipated needs with suggestions
        """
        needs = []
        
        # Time-based needs
        time_needs = self.need_anticipator.check_time_based_needs(context)
        needs.extend(time_needs)
        
        # Task-based needs
        task_needs = self.need_anticipator.check_task_based_needs(context)
        needs.extend(task_needs)
        
        # Environmental needs
        env_needs = self.need_anticipator.check_environmental_needs(context)
        needs.extend(env_needs)
        
        # Rank by urgency and confidence
        ranked_needs = sorted(needs, key=lambda n: (n.get('urgency', 0), n.get('confidence', 0)), reverse=True)
        
        return ranked_needs[:5]  # Top 5 needs
    
    def forecast_trends(self, data_type: str, horizon: int = 7) -> Dict:
        """
        Forecast trends for specified data type
        
        Args:
            data_type: Type of data to forecast
            horizon: Days to forecast ahead
            
        Returns:
            Forecast with confidence intervals
        """
        return self.trend_forecaster.forecast(data_type, horizon)
    
    def update_accuracy(self, prediction_id: str, actual_outcome: str):
        """Update prediction accuracy tracking"""
        self.accuracy_tracker.record(prediction_id, actual_outcome)
    
    def get_accuracy_stats(self) -> Dict:
        """Get prediction accuracy statistics"""
        return self.accuracy_tracker.get_stats()


class UserBehaviorPredictor:
    """Predicts user behavior patterns"""
    
    def get_patterns(self, context: Dict) -> List[Dict]:
        """Get behavior patterns from context"""
        patterns = []
        
        # Analyze recent actions
        recent_actions = context.get('recent_actions', [])
        if len(recent_actions) >= 3:
            # Look for sequences
            for i in range(len(recent_actions) - 2):
                sequence = recent_actions[i:i+3]
                patterns.append({
                    'sequence': sequence,
                    'next_action': self._predict_next_in_sequence(sequence),
                    'strength': 0.7,
                    'description': f"Common sequence: {' -> '.join(sequence)}"
                })
        
        return patterns
    
    def _predict_next_in_sequence(self, sequence: List[str]) -> str:
        """Predict next action in sequence"""
        # Simple prediction based on common patterns
        common_sequences = {
            ('open', 'browser', 'search'): 'read',
            ('check', 'email', 'reply'): 'send',
            ('create', 'document', 'write'): 'save'
        }
        
        seq_tuple = tuple(sequence)
        return common_sequences.get(seq_tuple, 'continue')


class TaskPredictor:
    """Predicts upcoming tasks"""
    
    def predict_tasks(self, context: Dict) -> List[Dict]:
        """Predict upcoming tasks"""
        tasks = []
        
        # Check calendar/schedule
        # Check recurring patterns
        # Check dependencies
        
        return tasks


class NeedAnticipator:
    """Anticipates user needs"""
    
    def check_time_based_needs(self, context: Dict) -> List[Dict]:
        """Check time-based needs"""
        needs = []
        hour = datetime.now().hour
        
        # Morning needs
        if 6 <= hour < 9:
            needs.append({
                'type': 'information',
                'description': 'Morning briefing',
                'suggestion': 'Would you like your daily briefing?',
                'urgency': 0.7,
                'confidence': 0.8
            })
        
        # Lunch time
        if 12 <= hour < 14:
            needs.append({
                'type': 'reminder',
                'description': 'Lunch break',
                'suggestion': 'Time for lunch break',
                'urgency': 0.5,
                'confidence': 0.6
            })
        
        return needs
    
    def check_task_based_needs(self, context: Dict) -> List[Dict]:
        """Check task-based needs"""
        needs = []
        
        active_tasks = context.get('active_tasks', [])
        for task in active_tasks:
            if task.get('deadline'):
                # Check if deadline approaching
                deadline = datetime.fromisoformat(task['deadline'])
                time_left = deadline - datetime.now()
                
                if time_left < timedelta(hours=2):
                    needs.append({
                        'type': 'reminder',
                        'description': f"Task deadline approaching: {task['name']}",
                        'suggestion': f"Complete {task['name']} soon",
                        'urgency': 0.9,
                        'confidence': 1.0
                    })
        
        return needs
    
    def check_environmental_needs(self, context: Dict) -> List[Dict]:
        """Check environmental needs"""
        needs = []
        
        # Check system resources
        # Check connectivity
        # Check battery/power
        
        return needs


class TrendForecaster:
    """Forecasts trends and patterns"""
    
    def forecast(self, data_type: str, horizon: int) -> Dict:
        """Generate forecast"""
        # Simple trend forecasting
        return {
            'data_type': data_type,
            'horizon': horizon,
            'trend': 'stable',
            'confidence': 0.7,
            'forecast_values': []
        }


class AccuracyTracker:
    """Tracks prediction accuracy"""
    
    def __init__(self):
        self.predictions = []
        self.correct = 0
        self.total = 0
    
    def record(self, prediction_id: str, actual: str):
        """Record prediction outcome"""
        self.total += 1
        # Compare and update
    
    def get_stats(self) -> Dict:
        """Get accuracy statistics"""
        accuracy = self.correct / self.total if self.total > 0 else 0.0
        return {
            'accuracy': accuracy,
            'total_predictions': self.total,
            'correct_predictions': self.correct
        }