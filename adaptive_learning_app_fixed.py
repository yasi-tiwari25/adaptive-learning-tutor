import streamlit as st
import random
from typing import Dict, List, Tuple

# Question bank with unique IDs for each question
QUESTION_BANK = {
    'addition': {
        'easy': [
            {
                'id': 'add_e1',
                'question': 'What is 5 + 3?',
                'answer': '8',
                'hint': 'Try counting on your fingers: start with 5 and add 3 more',
                'explanation': '5 + 3 = 8. You can think of this as 5 apples plus 3 more apples.'
            },
            {
                'id': 'add_e2',
                'question': 'What is 7 + 2?',
                'answer': '9',
                'hint': 'Start with 7 and count up 2 more numbers',
                'explanation': '7 + 2 = 9. Seven plus two equals nine.'
            },
            {
                'id': 'add_e3',
                'question': 'What is 4 + 6?',
                'answer': '10',
                'hint': 'Think about making 10 - what number plus 4 makes 10?',
                'explanation': '4 + 6 = 10. These numbers make a perfect 10!'
            },
            {
                'id': 'add_e4',
                'question': 'What is 8 + 1?',
                'answer': '9',
                'hint': 'What number comes after 8?',
                'explanation': '8 + 1 = 9. One more than eight is nine.'
            }
        ],
        'medium': [
            {
                'id': 'add_m1',
                'question': 'What is 15 + 27?',
                'answer': '42',
                'hint': 'Add the tens first, then the ones: 10 + 20 = 30, 5 + 7 = 12',
                'explanation': '15 + 27 = 42. Add tens: 10+20=30, add ones: 5+7=12, total: 30+12=42.'
            },
            {
                'id': 'add_m2',
                'question': 'What is 34 + 18?',
                'answer': '52',
                'hint': 'Break it down: 34 + 10 = 44, then add 8 more',
                'explanation': '34 + 18 = 52. You can add 34 + 10 = 44, then 44 + 8 = 52.'
            },
            {
                'id': 'add_m3',
                'question': 'What is 56 + 29?',
                'answer': '85',
                'hint': 'Try column addition: 6+9=15 (carry 1), 5+2+1=8',
                'explanation': '56 + 29 = 85. 6+9=15 (write 5, carry 1), 5+2+1=8.'
            },
            {
                'id': 'add_m4',
                'question': 'What is 23 + 45?',
                'answer': '68',
                'hint': 'Add tens: 20+40=60, add ones: 3+5=8',
                'explanation': '23 + 45 = 68. 20+40=60, 3+5=8, total: 60+8=68.'
            }
        ],
        'hard': [
            {
                'id': 'add_h1',
                'question': 'What is 127 + 89?',
                'answer': '216',
                'hint': 'Add hundreds, tens, and ones separately',
                'explanation': '127 + 89 = 216. 7+9=16 (carry 1), 2+8+1=11 (carry 1), 1+1=2.'
            },
            {
                'id': 'add_h2',
                'question': 'What is 245 + 178?',
                'answer': '423',
                'hint': 'Use column addition method carefully',
                'explanation': '245 + 178 = 423. 5+8=13 (carry 1), 4+7+1=12 (carry 1), 2+1+1=4.'
            },
            {
                'id': 'add_h3',
                'question': 'What is 456 + 289?',
                'answer': '745',
                'hint': 'Break down: 456 + 200 = 656, then + 80 = 736, then + 9 = 745',
                'explanation': '456 + 289 = 745. Add step by step: 456+200=656, +80=736, +9=745.'
            },
            {
                'id': 'add_h4',
                'question': 'What is 378 + 156?',
                'answer': '534',
                'hint': 'Add hundreds: 300+100=400, tens: 70+50=120, ones: 8+6=14',
                'explanation': '378 + 156 = 534. 300+100=400, 70+50=120, 8+6=14, total: 400+120+14=534.'
            }
        ]
    },
    'fractions': {
        'easy': [
            {
                'id': 'frac_e1',
                'question': 'What is 1/2 + 1/2?',
                'answer': '1',
                'hint': 'Two halves make one whole',
                'explanation': '1/2 + 1/2 = 1. Two halves equal one whole.'
            },
            {
                'id': 'frac_e2',
                'question': 'What is 1/4 + 1/4?',
                'answer': '1/2',
                'hint': 'Two quarters make half a whole',
                'explanation': '1/4 + 1/4 = 2/4 = 1/2. Two quarters equal half.'
            },
            {
                'id': 'frac_e3',
                'question': 'What is 3/4 - 1/4?',
                'answer': '1/2',
                'hint': 'Subtract the numerators: 3 - 1 = 2',
                'explanation': '3/4 - 1/4 = 2/4 = 1/2. Three quarters minus one quarter equals half.'
            },
            {
                'id': 'frac_e4',
                'question': 'What is 2/3 - 1/3?',
                'answer': '1/3',
                'hint': 'Subtract numerators: 2 - 1 = 1',
                'explanation': '2/3 - 1/3 = 1/3. Two thirds minus one third equals one third.'
            }
        ],
        'medium': [
            {
                'id': 'frac_m1',
                'question': 'What is 1/3 + 1/6?',
                'answer': '1/2',
                'hint': 'Find common denominator: 1/3 = 2/6',
                'explanation': '1/3 + 1/6 = 2/6 + 1/6 = 3/6 = 1/2. Convert to common denominator first.'
            },
            {
                'id': 'frac_m2',
                'question': 'What is 2/5 + 1/10?',
                'answer': '1/2',
                'hint': 'Convert 2/5 to tenths: 2/5 = 4/10',
                'explanation': '2/5 + 1/10 = 4/10 + 1/10 = 5/10 = 1/2.'
            },
            {
                'id': 'frac_m3',
                'question': 'What is 3/8 + 1/4?',
                'answer': '5/8',
                'hint': 'Convert 1/4 to eighths: 1/4 = 2/8',
                'explanation': '3/8 + 1/4 = 3/8 + 2/8 = 5/8.'
            },
            {
                'id': 'frac_m4',
                'question': 'What is 2/3 + 1/6?',
                'answer': '5/6',
                'hint': 'Convert 2/3 to sixths: 2/3 = 4/6',
                'explanation': '2/3 + 1/6 = 4/6 + 1/6 = 5/6.'
            }
        ],
        'hard': [
            {
                'id': 'frac_h1',
                'question': 'What is 2/3 + 3/4?',
                'answer': '17/12',
                'hint': 'Common denominator is 12: 2/3 = 8/12, 3/4 = 9/12',
                'explanation': '2/3 + 3/4 = 8/12 + 9/12 = 17/12. This is an improper fraction.'
            },
            {
                'id': 'frac_h2',
                'question': 'What is 5/6 - 1/3?',
                'answer': '1/2',
                'hint': 'Convert 1/3 to sixths: 1/3 = 2/6',
                'explanation': '5/6 - 1/3 = 5/6 - 2/6 = 3/6 = 1/2.'
            },
            {
                'id': 'frac_h3',
                'question': 'What is 7/8 + 2/3?',
                'answer': '37/24',
                'hint': 'Common denominator is 24: 7/8 = 21/24, 2/3 = 16/24',
                'explanation': '7/8 + 2/3 = 21/24 + 16/24 = 37/24.'
            },
            {
                'id': 'frac_h4',
                'question': 'What is 3/4 + 5/6?',
                'answer': '19/12',
                'hint': 'Common denominator is 12: 3/4 = 9/12, 5/6 = 10/12',
                'explanation': '3/4 + 5/6 = 9/12 + 10/12 = 19/12.'
            }
        ]
    },
    'algebra': {
        'easy': [
            {
                'id': 'alg_e1',
                'question': 'If x + 3 = 7, what is x?',
                'answer': '4',
                'hint': 'What number plus 3 equals 7?',
                'explanation': 'x + 3 = 7, so x = 7 - 3 = 4.'
            },
            {
                'id': 'alg_e2',
                'question': 'If 2x = 10, what is x?',
                'answer': '5',
                'hint': 'What number times 2 equals 10?',
                'explanation': '2x = 10, so x = 10 ÷ 2 = 5.'
            },
            {
                'id': 'alg_e3',
                'question': 'If x - 5 = 2, what is x?',
                'answer': '7',
                'hint': 'What number minus 5 equals 2?',
                'explanation': 'x - 5 = 2, so x = 2 + 5 = 7.'
            },
            {
                'id': 'alg_e4',
                'question': 'If x + 8 = 15, what is x?',
                'answer': '7',
                'hint': 'What number plus 8 equals 15?',
                'explanation': 'x + 8 = 15, so x = 15 - 8 = 7.'
            }
        ],
        'medium': [
            {
                'id': 'alg_m1',
                'question': 'If 3x + 4 = 13, what is x?',
                'answer': '3',
                'hint': 'First subtract 4 from both sides, then divide by 3',
                'explanation': '3x + 4 = 13, so 3x = 9, then x = 9 ÷ 3 = 3.'
            },
            {
                'id': 'alg_m2',
                'question': 'If 2x - 7 = 3, what is x?',
                'answer': '5',
                'hint': 'Add 7 to both sides, then divide by 2',
                'explanation': '2x - 7 = 3, so 2x = 10, then x = 10 ÷ 2 = 5.'
            },
            {
                'id': 'alg_m3',
                'question': 'If 4x + 1 = 17, what is x?',
                'answer': '4',
                'hint': 'Subtract 1, then divide by 4',
                'explanation': '4x + 1 = 17, so 4x = 16, then x = 16 ÷ 4 = 4.'
            },
            {
                'id': 'alg_m4',
                'question': 'If 5x - 3 = 12, what is x?',
                'answer': '3',
                'hint': 'Add 3 to both sides, then divide by 5',
                'explanation': '5x - 3 = 12, so 5x = 15, then x = 15 ÷ 5 = 3.'
            }
        ],
        'hard': [
            {
                'id': 'alg_h1',
                'question': 'If 5x - 12 = 18, what is x?',
                'answer': '6',
                'hint': 'Add 12 to both sides, then divide by 5',
                'explanation': '5x - 12 = 18, so 5x = 30, then x = 30 ÷ 5 = 6.'
            },
            {
                'id': 'alg_h2',
                'question': 'If 3x + 7 = 25, what is x?',
                'answer': '6',
                'hint': 'Subtract 7, then divide by 3',
                'explanation': '3x + 7 = 25, so 3x = 18, then x = 18 ÷ 3 = 6.'
            },
            {
                'id': 'alg_h3',
                'question': 'If 2x + 15 = 31, what is x?',
                'answer': '8',
                'hint': 'Subtract 15, then divide by 2',
                'explanation': '2x + 15 = 31, so 2x = 16, then x = 16 ÷ 2 = 8.'
            },
            {
                'id': 'alg_h4',
                'question': 'If 4x - 9 = 15, what is x?',
                'answer': '6',
                'hint': 'Add 9 to both sides, then divide by 4',
                'explanation': '4x - 9 = 15, so 4x = 24, then x = 24 ÷ 4 = 6.'
            }
        ]
    }
}

def init_session_state():
    """Initialize all session state variables - CRITICAL for maintaining state across reruns"""
    # Session control variables
    if 'session_active' not in st.session_state:
        st.session_state.session_active = False
    if 'question_index' not in st.session_state:
        st.session_state.question_index = 0  # Track which question (0-9) we're on
    if 'session_complete' not in st.session_state:
        st.session_state.session_complete = False
    
    # Question tracking variables
    if 'asked_question_ids' not in st.session_state:
        st.session_state.asked_question_ids = set()  # Track asked questions to prevent repeats
    if 'current_question' not in st.session_state:
        st.session_state.current_question = None
    if 'current_difficulty' not in st.session_state:
        st.session_state.current_difficulty = 'medium'  # Start at medium difficulty
    
    # Performance tracking
    if 'score' not in st.session_state:
        st.session_state.score = 0  # Total correct answers
    if 'topic_performance' not in st.session_state:
        st.session_state.topic_performance = {}  # Track performance per topic
    
    # UI state
    if 'feedback_message' not in st.session_state:
        st.session_state.feedback_message = ''
    if 'show_hint' not in st.session_state:
        st.session_state.show_hint = False

def get_available_questions(difficulty: str) -> List[Dict]:
    """Get all questions of a specific difficulty that haven't been asked yet"""
    available = []
    for topic in QUESTION_BANK:
        for question in QUESTION_BANK[topic][difficulty]:
            if question['id'] not in st.session_state.asked_question_ids:
                question_copy = question.copy()
                question_copy['topic'] = topic
                available.append(question_copy)
    return available

def get_next_question() -> Dict:
    """Select the next question based on current difficulty and availability"""
    # Try to get question from current difficulty
    available = get_available_questions(st.session_state.current_difficulty)
    
    if available:
        return random.choice(available)
    
    # Fallback: try other difficulties if current difficulty is exhausted
    difficulties = ['easy', 'medium', 'hard']
    current_idx = difficulties.index(st.session_state.current_difficulty)
    
    # Try nearby difficulties first
    for offset in [1, -1, 2, -2]:
        fallback_idx = current_idx + offset
        if 0 <= fallback_idx < len(difficulties):
            fallback_difficulty = difficulties[fallback_idx]
            fallback_available = get_available_questions(fallback_difficulty)
            if fallback_available:
                st.session_state.current_difficulty = fallback_difficulty
                return random.choice(fallback_available)
    
    # Last resort: any remaining question
    for difficulty in difficulties:
        remaining = get_available_questions(difficulty)
        if remaining:
            st.session_state.current_difficulty = difficulty
            return random.choice(remaining)
    
    # No questions left (shouldn't happen with proper bank)
    return None

def adjust_difficulty(is_correct: bool):
    """Adjust difficulty based on answer correctness"""
    difficulties = ['easy', 'medium', 'hard']
    current_idx = difficulties.index(st.session_state.current_difficulty)
    
    if is_correct:
        # Move to harder difficulty if possible
        if current_idx < len(difficulties) - 1:
            st.session_state.current_difficulty = difficulties[current_idx + 1]
    else:
        # Move to easier difficulty if possible
        if current_idx > 0:
            st.session_state.current_difficulty = difficulties[current_idx - 1]

def update_topic_performance(topic: str, is_correct: bool):
    """Update performance tracking for a topic"""
    if topic not in st.session_state.topic_performance:
        st.session_state.topic_performance[topic] = {'correct': 0, 'incorrect': 0}
    
    if is_correct:
        st.session_state.topic_performance[topic]['correct'] += 1
    else:
        st.session_state.topic_performance[topic]['incorrect'] += 1

def check_answer(user_answer: str):
    """Check answer and update state"""
    if not st.session_state.current_question:
        return
    
    correct_answer = st.session_state.current_question['answer'].strip()
    user_answer = user_answer.strip()
    
    is_correct = user_answer.lower() == correct_answer.lower()
    
    # Update score and performance
    if is_correct:
        st.session_state.score += 1
    
    update_topic_performance(st.session_state.current_question['topic'], is_correct)
    
    # Mark this question as asked
    st.session_state.asked_question_ids.add(st.session_state.current_question['id'])
    
    # Adjust difficulty for next question
    adjust_difficulty(is_correct)
    
    # Set feedback
    if is_correct:
        st.session_state.feedback_message = f"✅ Correct! Well done!"
    else:
        st.session_state.feedback_message = f"❌ Incorrect. {st.session_state.current_question['explanation']}"
    
    # Move to next question
    st.session_state.question_index += 1
    
    # Check if session is complete
    if st.session_state.question_index >= 10:
        st.session_state.session_complete = True
        st.session_state.session_active = False
    else:
        # Load next question
        st.session_state.current_question = get_next_question()

def start_new_session():
    """Start a new learning session"""
    # Reset session state
    st.session_state.session_active = True
    st.session_state.session_complete = False
    st.session_state.question_index = 0
    st.session_state.asked_question_ids = set()
    st.session_state.current_difficulty = 'medium'
    st.session_state.score = 0
    st.session_state.topic_performance = {}
    st.session_state.feedback_message = ''
    st.session_state.show_hint = False
    
    # Load first question
    st.session_state.current_question = get_next_question()

def show_session_summary():
    """Display the end-of-session summary"""
    st.markdown("## 🎯 Session Complete!")
    
    # Overall performance
    percentage = (st.session_state.score / 10) * 100
    st.markdown(f"### Your Score: {st.session_state.score}/10 ({percentage:.0f}%)")
    
    # Topic-wise performance
    if st.session_state.topic_performance:
        st.markdown("### Topic Performance")
        for topic, perf in st.session_state.topic_performance.items():
            total = perf['correct'] + perf['incorrect']
            if total > 0:
                topic_percentage = (perf['correct'] / total) * 100
                emoji = "🌟" if topic_percentage >= 70 else "📚" if topic_percentage >= 40 else "💪"
                st.markdown(f"**{topic.title()}**: {perf['correct']}/{total} ({topic_percentage:.0f}%) {emoji}")
    
    # Performance message
    if percentage >= 80:
        st.markdown("### 🎉 Excellent work! You're mastering these concepts!")
    elif percentage >= 60:
        st.markdown("### 🌱 Good progress! Keep practicing to improve!")
    else:
        st.markdown("### 💪 Keep trying! Every practice session helps you learn!")

def main():
    """Main application function"""
    st.set_page_config(
        page_title="Adaptive Learning Tutor",
        page_icon="🎓",
        layout="centered"
    )
    
    # Initialize session state - CRITICAL: This must be called on every rerun
    init_session_state()
    
    # App title
    st.markdown("# 🎓 Adaptive Learning Tutor")
    st.markdown("*Personalized math practice that adapts to your learning pace*")
    
    # Show start screen
    if not st.session_state.session_active and not st.session_state.session_complete:
        st.markdown("## Welcome to Your Learning Journey!")
        st.markdown("""
        This app helps you practice math with **10 unique questions per session**:
        - 📚 **Addition, Fractions, and Algebra** topics
        - 🎯 **Adaptive difficulty** that adjusts based on your performance
        - 💡 **Explanations** when you need help
        - 📊 **Performance tracking** to see your progress
        """)
        
        if st.button("🚀 Start Learning Session", type="primary", use_container_width=True):
            start_new_session()
            st.rerun()
    
    # Show active learning session
    elif st.session_state.session_active and st.session_state.current_question:
        # Question header
        st.markdown(f"## Question {st.session_state.question_index + 1} of 10")
        st.markdown(f"**Topic:** {st.session_state.current_question['topic'].title()}")
        st.markdown(f"**Difficulty:** {st.session_state.current_difficulty.title()}")
        
        # Question display
        st.markdown(f"### {st.session_state.current_question['question']}")
        
        # Answer input
        user_answer = st.text_input("Your answer:", placeholder="Type your answer here...", key="answer_input")
        
        # Buttons
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("✅ Submit Answer", type="primary", use_container_width=True):
                if user_answer:
                    check_answer(user_answer)
                    st.rerun()
                else:
                    st.warning("Please enter an answer!")
        
        with col2:
            if st.button("💡 Show Hint", use_container_width=True):
                st.session_state.show_hint = True
                st.rerun()
        
        # Show feedback
        if st.session_state.feedback_message:
            st.markdown(f"### {st.session_state.feedback_message}")
        
        # Show hint if requested
        if st.session_state.show_hint:
            st.info(f"💡 **Hint:** {st.session_state.current_question['hint']}")
        
        # Progress bar
        progress = st.session_state.question_index / 10
        st.progress(progress)
        st.markdown(f"Progress: {st.session_state.question_index}/10 questions")
    
    # Show session summary
    elif st.session_state.session_complete:
        show_session_summary()
        
        if st.button("🔄 Start New Session", type="primary", use_container_width=True):
            start_new_session()
            st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("*Made with ❤️ for Indian students*")

if __name__ == "__main__":
    main()
