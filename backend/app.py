from flask import Flask, request, jsonify, render_template, send_from_directory, url_for
from flask_cors import CORS
import json
import os
from datetime import datetime
from chatbot import initialize_chatbot
from advanced_nlp_model import initialize_advanced_model

# Initialize Flask app
app = Flask(__name__, 
            template_folder='../frontend',
            static_folder='../frontend',
            static_url_path='')

# Enable CORS
CORS(app)

# Initialize both chatbot models
chatbot = initialize_chatbot()
advanced_model = initialize_advanced_model()

# In-memory conversation history (consider using database for production)
conversation_history = []
MAX_HISTORY = 50


@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')


@app.route('/<path:filename>')
def serve_static(filename):
    """Serve static files (CSS, JS, etc.)"""
    return send_from_directory(app.static_folder, filename)


@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat requests"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'success': False,
                'error': 'Empty message'
            }), 400
        
        # Get chatbot response
        bot_response = chatbot.get_response(user_message)
        
        # Store in conversation history
        conversation_entry = {
            'timestamp': datetime.now().isoformat(),
            'user_message': user_message,
            'bot_response': bot_response['response'],
            'confidence': bot_response.get('confidence', 0),
            'intent': bot_response.get('intent', 'GENERAL')
        }
        
        conversation_history.append(conversation_entry)
        
        # Keep history size manageable
        if len(conversation_history) > MAX_HISTORY:
            conversation_history.pop(0)
        
        return jsonify({
            'success': True,
            'response': bot_response['response'],
            'confidence': bot_response.get('confidence', 0),
            'intent': bot_response.get('intent', 'GENERAL')
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/suggestions', methods=['POST'])
def get_suggestions():
    """Get FAQ suggestions based on user input"""
    try:
        data = request.get_json()
        user_input = data.get('input', '').strip()
        limit = data.get('limit', 3)
        
        if not user_input:
            return jsonify({
                'success': False,
                'suggestions': []
            }), 400
        
        suggestions = chatbot.get_suggestions(user_input, limit)
        
        # Filter out low-scoring suggestions
        relevant_suggestions = [s for s in suggestions if s['score'] > 20]
        
        return jsonify({
            'success': True,
            'suggestions': relevant_suggestions[:limit]
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/faq', methods=['GET'])
def get_all_faqs():
    """Get all FAQs (for reference/browsing)"""
    try:
        faq_data = []
        for faq in chatbot.faqs:
            faq_data.append({
                'id': faq.get('id'),
                'question': faq.get('question'),
                'answer': faq.get('answer'),
                'intent': faq.get('intent')
            })
        
        return jsonify({
            'success': True,
            'faqs': faq_data,
            'total': len(faq_data)
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/faq/<int:faq_id>', methods=['GET'])
def get_faq_by_id(faq_id):
    """Get specific FAQ by ID"""
    try:
        for faq in chatbot.faqs:
            if faq.get('id') == faq_id:
                return jsonify({
                    'success': True,
                    'faq': faq
                }), 200
        
        return jsonify({
            'success': False,
            'error': 'FAQ not found'
        }), 404
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/history', methods=['GET'])
def get_conversation_history():
    """Get conversation history (for analytics)"""
    try:
        return jsonify({
            'success': True,
            'history': conversation_history,
            'count': len(conversation_history)
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/clear-history', methods=['POST'])
def clear_history():
    """Clear conversation history"""
    try:
        global conversation_history
        conversation_history = []
        
        return jsonify({
            'success': True,
            'message': 'Conversation history cleared'
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'success': True,
        'status': 'healthy',
        'faqs_loaded': len(chatbot.faqs)
    }), 200


# ==================== ADVANCED NLP API ENDPOINTS ====================

@app.route('/api/advanced-chat', methods=['POST'])
def advanced_chat():
    """
    Advanced chatbot endpoint using comprehensive NLP model
    Provides more intelligent and context-aware responses
    """
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        model_type = data.get('model', 'advanced')  # 'advanced' or 'standard'
        
        if not user_message:
            return jsonify({
                'success': False,
                'error': 'Empty message'
            }), 400
        
        # Use advanced model for comprehensive answers
        if model_type == 'advanced':
            response = advanced_model.generate_comprehensive_answer(user_message)
        else:
            # Fall back to standard model
            response = chatbot.get_response(user_message)
            response = {
                'success': True,
                'response': response['response'],
                'confidence': response.get('confidence', 0),
                'intent': response.get('intent', 'GENERAL')
            }
        
        # Store in conversation history
        conversation_entry = {
            'timestamp': datetime.now().isoformat(),
            'user_message': user_message,
            'bot_response': response.get('response') if response.get('success') else 'Error',
            'confidence': response.get('confidence', 0),
            'intent': response.get('intent', 'GENERAL'),
            'model_used': model_type
        }
        
        conversation_history.append(conversation_entry)
        if len(conversation_history) > MAX_HISTORY:
            conversation_history.pop(0)
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/advanced-search', methods=['POST'])
def advanced_search():
    """
    Advanced FAQ search with relevance ranking
    Returns multiple relevant results ranked by relevance
    """
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        limit = data.get('limit', 5)
        
        if not query:
            return jsonify({
                'success': False,
                'error': 'Empty query'
            }), 400
        
        # Search using advanced model
        results = advanced_model.search_faqs(query, limit)
        
        search_results = []
        for faq in results:
            relevance_score = advanced_model.calculate_relevance_score(query, faq)
            search_results.append({
                'id': faq.get('id'),
                'question': faq.get('question'),
                'answer': faq.get('answer'),
                'intent': faq.get('intent'),
                'relevance_score': round(relevance_score * 100, 2)
            })
        
        return jsonify({
            'success': True,
            'results': search_results,
            'total': len(search_results),
            'query': query
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/question-analysis', methods=['POST'])
def question_analysis():
    """
    Analyze user question to extract:
    - Intent
    - Entities (numbers, terms, etc.)
    - Semantic components
    """
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({
                'success': False,
                'error': 'Empty question'
            }), 400
        
        # Extract information
        intent = advanced_model.extract_intent(question)
        entities = advanced_model.extract_entities(question)
        
        return jsonify({
            'success': True,
            'question': question,
            'intent': intent,
            'entities': entities,
            'preprocessed': advanced_model.preprocess_text(question)
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/related-faqs/<int:faq_id>', methods=['GET'])
def get_related_faqs(faq_id):
    """
    Get FAQs related to a specific FAQ
    Useful for providing follow-up suggestions
    """
    try:
        limit = request.args.get('limit', 3, type=int)
        related = advanced_model.get_related_faqs(faq_id, limit)
        
        results = []
        for faq in related:
            results.append({
                'id': faq.get('id'),
                'question': faq.get('question'),
                'answer': faq.get('answer'),
                'intent': faq.get('intent')
            })
        
        return jsonify({
            'success': True,
            'related_faqs': results,
            'count': len(results)
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/answer-quality', methods=['POST'])
def answer_quality():
    """
    Evaluate the quality/relevance of an answer to a question
    Returns confidence and quality metrics
    """
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        answer = data.get('answer', '').strip()
        
        if not question or not answer:
            return jsonify({
                'success': False,
                'error': 'Question and answer required'
            }), 400
        
        # Calculate semantic similarity
        similarity = advanced_model.calculate_semantic_similarity(question, answer)
        
        return jsonify({
            'success': True,
            'question': question,
            'answer': answer[:100] + '...' if len(answer) > 100 else answer,
            'quality_score': round(similarity * 100, 2),
            'quality_level': 'High' if similarity > 0.7 else 'Medium' if similarity > 0.4 else 'Low'
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/intent-detection', methods=['POST'])
def intent_detection():
    """
    Detect and classify the intent of user questions
    Useful for routing to appropriate department
    """
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({
                'success': False,
                'error': 'Empty question'
            }), 400
        
        intent = advanced_model.extract_intent(question)
        
        # Map intent to department
        intent_departments = {
            'ADMISSION': {'department': 'Admissions Office', 'email': 'admissions@sece.edu.in'},
            'FEES': {'department': 'Finance Office', 'email': 'finance@sece.edu.in'},
            'ACCREDITATION': {'department': 'Academic Affairs', 'email': 'academics@sece.edu.in'},
            'PLACEMENTS': {'department': 'Placement Office', 'email': 'placements@sece.edu.in'},
            'INFRASTRUCTURE': {'department': 'Administration', 'email': 'admin@sece.edu.in'},
            'GENERAL': {'department': 'Reception', 'email': 'info@sece.edu.in'}
        }
        
        return jsonify({
            'success': True,
            'question': question,
            'detected_intent': intent,
            'department': intent_departments.get(intent, intent_departments['GENERAL'])
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/compare-models', methods=['POST'])
def compare_models():
    """
    Compare responses from standard and advanced models
    Useful for testing and quality assurance
    """
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        
        if not query:
            return jsonify({
                'success': False,
                'error': 'Empty query'
            }), 400
        
        # Get response from standard model
        standard_response = chatbot.get_response(query)
        
        # Get response from advanced model
        advanced_response = advanced_model.generate_comprehensive_answer(query)
        
        return jsonify({
            'success': True,
            'query': query,
            'standard_model': {
                'response': standard_response['response'],
                'confidence': standard_response.get('confidence', 0),
                'intent': standard_response.get('intent', 'GENERAL')
            },
            'advanced_model': {
                'response': advanced_response.get('response', ''),
                'confidence': advanced_response.get('confidence', 0),
                'intent': advanced_response.get('intent', 'GENERAL'),
                'answer_sources': advanced_response.get('answer_sources', 0)
            }
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    # For development only
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000,
        use_reloader=False
    )
