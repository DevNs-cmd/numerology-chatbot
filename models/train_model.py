import json
import numpy as np
from backend.llm_model import AdvancedNumerologyLLM
import os

def create_training_data():
    """Create comprehensive numerology training dataset"""
    training_data = []
    
    # Life Path training examples
    life_path_examples = [
        {
            "question": "What is life path number 1?",
            "answer": "Life Path 1 represents leadership, independence, and ambition. You are a natural-born leader with strong willpower and pioneering spirit."
        },
        {
            "question": "Tell me about life path 5",
            "answer": "Life Path 5 is the freedom seeker. You are adventurous, versatile, and thrive on change and new experiences."
        },
        {
            "question": "What does life path 7 mean?",
            "answer": "Life Path 7 is the seeker of truth. You are analytical, spiritual, introspective, and have a deep desire for knowledge and understanding."
        },
        {
            "question": "Explain life path number 9",
            "answer": "Life Path 9 represents humanitarianism and compassion. You are idealistic, tolerant, and have a strong desire to make the world better."
        }
    ]
    
    # Compatibility training examples
    compatibility_examples = [
        {
            "question": "Are life path 1 and 2 compatible?",
            "answer": "Life Path 1 and 2 have excellent compatibility. 1 provides leadership while 2 offers diplomacy, creating a balanced partnership."
        },
        {
            "question": "What about compatibility between 3 and 5?",
            "answer": "Life Path 3 and 5 make an exciting pair! Both love adventure and creativity, making for a dynamic and fun relationship."
        },
        {
            "question": "How compatible are 4 and 7?",
            "answer": "4 and 7 complement each other well. 4 provides stability while 7 offers depth, creating a balanced spiritual partnership."
        }
    ]
    
    # Calculation training examples
    calculation_examples = [
        {
            "question": "How do I calculate my life path number?",
            "answer": "To calculate your Life Path number, add all digits of your birth date and reduce to a single digit. Example: 07/15/1990 = 7+1+5+1+9+9+0=32, 3+2=5"
        },
        {
            "question": "What is the method for life path calculation?",
            "answer": "Life Path calculation involves reducing your birth date digits sequentially until you get a single digit or master number (11,22,33)."
        }
    ]
    
    # General knowledge examples
    general_examples = [
        {
            "question": "What is numerology?",
            "answer": "Numerology is the ancient metaphysical science that studies the mystical relationship between numbers and life events."
        },
        {
            "question": "How can numerology help me?",
            "answer": "Numerology can provide insights into your personality, relationships, career choices, and life purpose through number vibrations."
        },
        {
            "question": "What are master numbers?",
            "answer": "Master numbers 11, 22, and 33 possess higher spiritual potential and represent intensified versions of their root numbers."
        }
    ]
    
    training_data.extend(life_path_examples)
    training_data.extend(compatibility_examples)
    training_data.extend(calculation_examples)
    training_data.extend(general_examples)
    
    return training_data

def augment_training_data(base_data):
    """Augment training data with variations"""
    augmented_data = []
    
    # Synonym replacements for question augmentation
    synonyms = {
        "what": ["explain", "describe", "tell me about"],
        "life path": ["birth number", "destiny number", "path number"],
        "compatibility": ["relationship", "partnership", "match"],
        "calculate": ["compute", "determine", "find"]
    }
    
    for item in base_data:
        augmented_data.append(item)  # Original
        
        # Create variations
        question = item['question'].lower()
        if 'life path' in question:
            variant = question.replace('life path', 'birth number')
            augmented_data.append({
                'question': variant[0].upper() + variant[1:],
                'answer': item['answer']
            })
        
        if 'compatibility' in question:
            variant = question.replace('compatibility', 'relationship match')
            augmented_data.append({
                'question': variant[0].upper() + variant[1:],
                'answer': item['answer']
            })
    
    return augmented_data

def main():
    """Main training function"""
    print("🔮 Starting Advanced Numerology LLM Training...")
    
    # Create training data
    print("📊 Creating training dataset...")
    base_data = create_training_data()
    training_data = augment_training_data(base_data)
    
    print(f"📈 Training dataset size: {len(training_data)} examples")
    
    # Save training data
    os.makedirs('../models', exist_ok=True)
    with open('../models/training_data.json', 'w') as f:
        json.dump(training_data, f, indent=2)
    
    # Initialize and train model
    llm = AdvancedNumerologyLLM()
    
    print("🏋️ Training model... (This may take a while)")
    history = llm.train(training_data, epochs=100)
    
    print("✅ Training completed!")
    print(f"📊 Final training accuracy: {history.history['accuracy'][-1]:.2f}")
    print(f"📊 Final validation accuracy: {history.history['val_accuracy'][-1]:.2f}")
    
    # Test the model
    test_questions = [
        "What is life path 3?",
        "Are 2 and 6 compatible?",
        "How does numerology work?"
    ]
    
    print("\n🧪 Testing model:")
    for question in test_questions:
        response = llm.generate_response(question)
        print(f"Q: {question}")
        print(f"A: {response}\n")

if __name__ == "__main__":
    main()
