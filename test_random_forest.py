#!/usr/bin/env python3
"""
Test script to verify Random Forest implementation
"""

from flask import Flask
from models import db, User
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import os

def test_random_forest():
    """Test the Random Forest implementation"""
    
    print("🧪 Testing Random Forest Career Prediction System")
    print("=" * 50)
    
    # Load dataset
    csv_path = '10th_prediction_with_skills.csv'
    df = pd.read_csv(csv_path, header=0, dtype=str)
    df.columns = [col.strip() for col in df.columns]
    
    print(f"📊 Dataset loaded: {len(df)} records")
    print(f"📋 Unique careers: {len(df['Job profession'].unique())}")
    
    # Test encoding
    quiz_cols = ['Linguistic', 'Musical', 'Bodily', 'Logical - Mathematical', 
                'Spatial-Visualization', 'Interpersonal', 'Intrapersonal', 'Naturalist']
    
    def encode_answers(row):
        encoded = []
        for q in quiz_cols:
            val = str(row[q]).strip().upper()
            if val in ['A', 'B', 'C', 'D']:
                encoded.append(ord(val) - ord('A'))
            else:
                encoded.append(0)
        return encoded
    
    X = df.apply(encode_answers, axis=1, result_type='expand')
    y = df['Job profession'].astype(str).str.strip()
    
    print(f"🔢 Features shape: {X.shape}")
    print(f"🎯 Target shape: {y.shape}")
    
    # Train Random Forest
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X, y)
    
    print(f"🌳 Random Forest trained with {rf.n_estimators} trees")
    print(f"📈 Model score: {rf.score(X, y):.3f}")
    
    # Test prediction
    test_answers = [0, 1, 2, 0, 0, 1, 0, 1]  # Sample answers (A, B, C, A, A, B, A, B)
    probs = rf.predict_proba([test_answers])[0]
    careers = rf.classes_
    
    # Get top 3 predictions
    top_indices = probs.argsort()[-3:][::-1]
    
    print("\n🎯 Sample Prediction (A, B, C, A, A, B, A, B):")
    print("-" * 40)
    
    for i, idx in enumerate(top_indices, 1):
        career = careers[idx]
        probability = probs[idx] * 100
        
        # Get career details from dataset
        career_data = df[df['Job profession'] == career].iloc[0]
        interests = career_data['Interests']
        skills = career_data['Skills']
        
        print(f"{i}. {career}")
        print(f"   Quiz Score: {probability:.1f}%")
        print(f"   Interests: {interests}")
        print(f"   Skills: {skills}")
        print()
    
    # Test weighted scoring
    print("🔄 Testing Weighted Scoring:")
    print("-" * 30)
    
    # Simulate user profile
    user_interests = "Science"
    user_skills = "Research, Problem Solving"
    
    for i, idx in enumerate(top_indices, 1):
        career = careers[idx]
        quiz_score = probs[idx] * 100
        
        career_data = df[df['Job profession'] == career].iloc[0]
        career_interests = str(career_data['Interests']).lower()
        career_skills = str(career_data['Skills']).lower()
        
        # Interest matching (25% weight)
        interests_score = 0
        if user_interests.lower() in career_interests:
            interests_score = 100
        
        # Skills matching (25% weight)
        skills_score = 0
        user_skill_list = [skill.strip().lower() for skill in user_skills.split(',')]
        career_skill_list = [skill.strip().lower() for skill in career_skills.split(',')]
        
        matches = 0
        for user_skill in user_skill_list:
            for career_skill in career_skill_list:
                if user_skill in career_skill or career_skill in user_skill:
                    matches += 1
                    break
        
        if matches > 0:
            skills_score = min(100, (matches / len(user_skill_list)) * 100)
        
        # Calculate weighted score (Quiz: 50%, Interests: 25%, Skills: 25%)
        weighted_score = 0.50 * quiz_score + 0.25 * interests_score + 0.25 * skills_score
        
        print(f"{i}. {career}")
        print(f"   Quiz: {quiz_score:.1f}% (50% weight)")
        print(f"   Interests: {interests_score:.1f}% (25% weight)")
        print(f"   Skills: {skills_score:.1f}% (25% weight)")
        print(f"   Final Score: {weighted_score:.1f}%")
        print()
    
    print("✅ Random Forest implementation test completed!")

if __name__ == '__main__':
    test_random_forest()
