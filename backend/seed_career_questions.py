#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
django.setup()

from career.models import AssessmentQuestion

def seed_questions():
    """Seed assessment questions"""
    questions = []
    
    # APTITUDE QUESTIONS (10 questions)
    aptitude_questions = [
        {
            'section': 'APTITUDE',
            'question_number': 1,
            'question_text': 'Solve this: 15 x 4 + 20 ÷ 5 - 10 = ?',
            'option_a': '50', 'option_b': '60', 'option_c': '70', 'option_d': '40',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
        },
        {
            'section': 'APTITUDE',
            'question_number': 2,
            'question_text': 'Which number comes next in the series: 2, 6, 12, 20, 30, ?',
            'option_a': '40', 'option_b': '42', 'option_c': '44', 'option_d': '46',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
        },
        {
            'section': 'APTITUDE',
            'question_number': 3,
            'question_text': 'If CLOUD is coded as DMPVE, how is RAIN coded?',
            'option_a': 'SBJO', 'option_b': 'SBJO', 'option_c': 'SBON', 'option_d': 'SBJN',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
        },
        {
            'section': 'APTITUDE',
            'question_number': 4,
            'question_text': 'Find the odd one out: Apple, Mango, Carrot, Orange',
            'option_a': 'Apple', 'option_b': 'Mango', 'option_c': 'Carrot', 'option_d': 'Orange',
            'option_a_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 2},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 2},
            'option_c_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 2},
            'option_d_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 2},
        },
        {
            'section': 'APTITUDE',
            'question_number': 5,
            'question_text': 'A train travels 240 km in 4 hours. What is its speed?',
            'option_a': '50 km/h', 'option_b': '60 km/h', 'option_c': '70 km/h', 'option_d': '80 km/h',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
        },
        {
            'section': 'APTITUDE',
            'question_number': 6,
            'question_text': 'What comes next: AZ, BY, CX, ?',
            'option_a': 'DW', 'option_b': 'DV', 'option_c': 'DW', 'option_d': 'DX',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
        },
        {
            'section': 'APTITUDE',
            'question_number': 7,
            'question_text': 'Complete the pattern: 1, 1, 2, 3, 5, 8, ?',
            'option_a': '11', 'option_b': '13', 'option_c': '12', 'option_d': '14',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
        },
        {
            'section': 'APTITUDE',
            'question_number': 8,
            'question_text': 'Which shape comes next in: □, △, ○, □, △, ?',
            'option_a': '○', 'option_b': '□', 'option_c': '△', 'option_d': '☆',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 3},
            'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 3},
            'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 3},
            'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 3},
        },
        {
            'section': 'APTITUDE',
            'question_number': 9,
            'question_text': 'If 5 workers can build 5 houses in 5 days, how many days do 10 workers need to build 10 houses?',
            'option_a': '5 days', 'option_b': '10 days', 'option_c': '7 days', 'option_d': '3 days',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
        },
        {
            'section': 'APTITUDE',
            'question_number': 10,
            'question_text': 'Choose the word that cannot be formed from "EDUCATION":',
            'option_a': 'ACTION', 'option_b': 'CAUTION', 'option_c': 'DANCE', 'option_d': 'NOTICE',
            'option_a_streams': {'PCM': 2, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 3},
            'option_b_streams': {'PCM': 2, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 3},
            'option_c_streams': {'PCM': 2, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 3},
            'option_d_streams': {'PCM': 2, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 3},
        },
    ]
    questions.extend(aptitude_questions)
    
    # INTEREST QUESTIONS (10 questions)
    interest_questions = [
        {
            'section': 'INTEREST',
            'question_number': 1,
            'question_text': 'Which activity do you enjoy the most?',
            'option_a': 'Solving math problems and puzzles', 'option_b': 'Conducting science experiments', 'option_c': 'Managing a small business project', 'option_d': 'Creating art or writing stories',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 2},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'INTEREST',
            'question_number': 2,
            'question_text': 'What type of books do you prefer reading?',
            'option_a': 'Science and Technology', 'option_b': 'Biography and History', 'option_c': 'Business and Economics', 'option_d': 'Literature and Poetry',
            'option_a_streams': {'PCM': 3, 'PCB': 3, 'COMMERCE': 1, 'ARTS': 1},
            'option_b_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'INTEREST',
            'question_number': 3,
            'question_text': 'Which subject interests you the most?',
            'option_a': 'Mathematics', 'option_b': 'Biology', 'option_c': 'Accountancy', 'option_d': 'Psychology',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
            'option_c_streams': {'COMMERCE': 3, 'PCM': 1, 'PCB': 1, 'ARTS': 2},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCB': 1, 'PCM': 1},
        },
        {
            'section': 'INTEREST',
            'question_number': 4,
            'question_text': 'What do you like to do in your free time?',
            'option_a': 'Building or fixing things', 'option_b': 'Observing nature and animals', 'option_c': 'Planning events or budgets', 'option_d': 'Drawing, painting, or playing music',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 2},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'INTEREST',
            'question_number': 5,
            'question_text': 'Which career would you prefer?',
            'option_a': 'Software Engineer', 'option_b': 'Doctor', 'option_c': 'Chartered Accountant', 'option_d': 'Journalist',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
            'option_c_streams': {'COMMERCE': 3, 'PCM': 1, 'PCB': 1, 'ARTS': 2},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'INTEREST',
            'question_number': 6,
            'question_text': 'What type of movies do you enjoy?',
            'option_a': 'Sci-Fi and Action', 'option_b': 'Documentaries', 'option_c': 'Business dramas', 'option_d': 'Independent films',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 2},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 2},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'INTEREST',
            'question_number': 7,
            'question_text': 'Which skill would you like to develop?',
            'option_a': 'Programming and coding', 'option_b': 'Medical knowledge', 'option_c': 'Financial planning', 'option_d': 'Creative writing',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'INTEREST',
            'question_number': 8,
            'question_text': 'What topics do you discuss with friends?',
            'option_a': 'Technology and gadgets', 'option_b': 'Health and environment', 'option_c': 'Money and investments', 'option_d': 'Art and culture',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'INTEREST',
            'question_number': 9,
            'question_text': 'Which activity seems most appealing?',
            'option_a': 'Designing a website', 'option_b': 'Researching diseases', 'option_c': 'Starting a company', 'option_d': 'Making a film',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 2},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'INTEREST',
            'question_number': 10,
            'question_text': 'What would you like to learn more about?',
            'option_a': 'How computers work', 'option_b': 'How the human body works', 'option_c': 'How markets work', 'option_d': 'How people think',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCB': 1, 'PCM': 1},
        },
    ]
    questions.extend(interest_questions)
    
    # PERSONALITY QUESTIONS (10 questions)
    personality_questions = [
        {
            'section': 'PERSONALITY',
            'question_number': 1,
            'question_text': 'In a group project, what role do you prefer?',
            'option_a': 'Leading and organizing', 'option_b': 'Researching and planning', 'option_c': 'Supporting and coordinating', 'option_d': 'Creative brainstorming',
            'option_a_streams': {'COMMERCE': 3, 'PCM': 2, 'PCB': 2, 'ARTS': 2},
            'option_b_streams': {'PCB': 3, 'PCM': 3, 'COMMERCE': 2, 'ARTS': 2},
            'option_c_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCB': 2, 'PCM': 2},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 2, 'PCB': 2},
        },
        {
            'section': 'PERSONALITY',
            'question_number': 2,
            'question_text': 'How do you prefer to work?',
            'option_a': 'Independently', 'option_b': 'In a team', 'option_c': 'With guidance', 'option_d': 'Mix of both',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_b_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
            'option_c_streams': {'PCB': 3, 'COMMERCE': 2, 'ARTS': 2, 'PCM': 2},
            'option_d_streams': {'COMMERCE': 2, 'ARTS': 2, 'PCM': 2, 'PCB': 2},
        },
        {
            'section': 'PERSONALITY',
            'question_number': 3,
            'question_text': 'When faced with a problem, you usually:',
            'option_a': 'Analyze logically and find a solution', 'option_b': 'Research thoroughly before acting', 'option_c': 'Discuss with others', 'option_d': 'Trust your intuition',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 2, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCB': 2, 'PCM': 2},
        },
        {
            'section': 'PERSONALITY',
            'question_number': 4,
            'question_text': 'What motivates you the most?',
            'option_a': 'Achievement and success', 'option_b': 'Making a difference', 'option_c': 'Financial security', 'option_d': 'Creative expression',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 3, 'PCB': 2, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'ARTS': 2, 'COMMERCE': 2, 'PCM': 2},
            'option_c_streams': {'COMMERCE': 3, 'PCM': 2, 'PCB': 2, 'ARTS': 2},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'PERSONALITY',
            'question_number': 5,
            'question_text': 'How do you handle stress?',
            'option_a': 'Work harder to solve it', 'option_b': 'Take a step back and analyze', 'option_c': 'Talk to friends/family', 'option_d': 'Express through creative outlets',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 2, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
            'option_d_streams': {'ARTS': 3, 'PCB': 2, 'COMMERCE': 2, 'PCM': 1},
        },
        {
            'section': 'PERSONALITY',
            'question_number': 6,
            'question_text': 'When learning something new, you prefer:',
            'option_a': 'Hands-on practice', 'option_b': 'Reading and research', 'option_c': 'Learning from others', 'option_d': 'Experimenting freely',
            'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 2, 'PCB': 2},
        },
        {
            'section': 'PERSONALITY',
            'question_number': 7,
            'question_text': 'What describes you best?',
            'option_a': 'Practical and logical', 'option_b': 'Curious and analytical', 'option_c': 'Social and outgoing', 'option_d': 'Imaginative and creative',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 2, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 3, 'COMMERCE': 2, 'ARTS': 2},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'PERSONALITY',
            'question_number': 8,
            'question_text': 'When making decisions, you rely on:',
            'option_a': 'Facts and data', 'option_b': 'Research and evidence', 'option_c': 'Discussion and consensus', 'option_d': 'Gut feeling',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 2, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCB': 2, 'PCM': 2},
        },
        {
            'section': 'PERSONALITY',
            'question_number': 9,
            'question_text': 'How do you prefer to communicate?',
            'option_a': 'Direct and factual', 'option_b': 'Through writing', 'option_c': 'Through discussion', 'option_d': 'Through creative expression',
            'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 2, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 3},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
        {
            'section': 'PERSONALITY',
            'question_number': 10,
            'question_text': 'What type of environment do you thrive in?',
            'option_a': 'Structured and organized', 'option_b': 'Research-oriented', 'option_c': 'Dynamic and social', 'option_d': 'Flexible and creative',
            'option_a_streams': {'COMMERCE': 3, 'PCM': 2, 'PCB': 2, 'ARTS': 1},
            'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 2},
            'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
            'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
        },
    ]
    questions.extend(personality_questions)
    
    # Create or update questions
    created_count = 0
    for q_data in questions:
        question, created = AssessmentQuestion.objects.update_or_create(
            section=q_data['section'],
            question_number=q_data['question_number'],
            defaults=q_data
        )
        if created:
            created_count += 1
    
    print(f"Total questions: {len(questions)}")
    print(f"Created: {created_count}")
    print(f"Updated: {len(questions) - created_count}")
    
    # Verify counts
    for section in ['APTITUDE', 'INTEREST', 'PERSONALITY']:
        count = AssessmentQuestion.objects.filter(section=section).count()
        print(f"{section}: {count} questions")

if __name__ == '__main__':
    seed_questions()

