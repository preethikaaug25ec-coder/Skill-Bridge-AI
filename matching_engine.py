import re
from typing import Iterable

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

WEIGHTS = {
    'semantic': 0.30,
    'skill': 0.25,
    'location': 0.15,
    'experience': 0.10,
    'availability': 0.10,
    'interest': 0.10,
}


def normalize_text(value):
    if not value:
        return ""
    return re.sub(r'\s+', ' ', str(value)).strip().lower()


def parse_list(value):
    if not value:
        return []
    if isinstance(value, list):
        return [str(v).strip() for v in value if str(v).strip()]
    return [part.strip() for part in str(value).split(',') if part.strip()]


def match_set_score(user_skills, required_skills, preferred_skills):
    required = set(str(s).strip().lower() for s in required_skills)
    preferred = set(str(s).strip().lower() for s in preferred_skills)
    user = set(str(s).strip().lower() for s in user_skills)
    if not required and not preferred:
        return 0.0, [], []
    combined = required | preferred
    matched = sorted(user & combined)
    missing = sorted((required | preferred) - user)
    if not combined:
        return 100.0, matched, missing
    score = len(matched) / len(combined) * 100
    return score, matched, missing


def compute_location_score(user_location, preferred_location, opportunity_location, remote_available, work_type):
    user_location = normalize_text(user_location)
    preferred_location = normalize_text(preferred_location)
    opportunity_location = normalize_text(opportunity_location)
    if remote_available:
        if 'remote' in normalize_text(work_type):
            return 100
        if user_location and preferred_location and ('remote' in preferred_location or 'anywhere' in preferred_location):
            return 100
        return 85
    if not user_location or not opportunity_location:
        return 50
    if user_location == opportunity_location:
        return 100
    if preferred_location and (preferred_location == opportunity_location or preferred_location == user_location):
        return 90
    if user_location in opportunity_location or opportunity_location in user_location:
        return 80
    return 40


def compute_experience_score(user_years, minimum_experience):
    try:
        user_years = float(user_years or 0)
    except (TypeError, ValueError):
        user_years = 0.0
    minimum_experience = float(minimum_experience or 0)
    if minimum_experience == 0:
        return 100
    if user_years >= minimum_experience:
        return 100
    if user_years == 0:
        return 35
    return min(100, max(15, round((user_years / minimum_experience) * 100, 2)))


def compute_availability_score(user_availability, opportunity_availability):
    user_a = normalize_text(user_availability)
    opp_a = normalize_text(opportunity_availability)
    if not user_a or not opp_a:
        return 70
    if user_a == opp_a:
        return 100
    if 'full-time' in user_a and 'full-time' in opp_a:
        return 100
    if 'full-time' in user_a and 'part-time' in opp_a:
        return 80
    if 'part-time' in user_a and 'full-time' in opp_a:
        return 70
    if 'flexible' in user_a or 'flexible' in opp_a:
        return 90
    return 60


def compute_interest_score(user_interests, opportunity_title, opportunity_category, opportunity_description):
    user_set = {normalize_text(i) for i in parse_list(user_interests)}
    text = normalize_text(' '.join([opportunity_title, opportunity_category, opportunity_description]))
    opportunity_tokens = set(re.findall(r"\b[a-zA-Z]+\b", text))
    if not user_set or not opportunity_tokens:
        return 75
    overlap = len(user_set & {token.lower() for token in opportunity_tokens})
    if overlap:
        return min(100, 75 + overlap * 10)
    return 50


def compute_semantic_similarity(user_text, opportunity_text):
    if not user_text or not opportunity_text:
        return 0.0
    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
    docs = [user_text, opportunity_text]
    vectors = vectorizer.fit_transform(docs)
    cosine = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    return float(cosine) * 100


def calculate_match(user, opportunity):
    user_skills = parse_list(user.get('skills')) if isinstance(user, dict) else parse_list(getattr(user, 'skills', ''))
    user_interests = parse_list(user.get('interests')) if isinstance(user, dict) else parse_list(getattr(user, 'interests', ''))
    req_skills = parse_list(opportunity.get('required_skills')) if isinstance(opportunity, dict) else parse_list(getattr(opportunity, 'required_skills', ''))
    pref_skills = parse_list(opportunity.get('preferred_skills')) if isinstance(opportunity, dict) else parse_list(getattr(opportunity, 'preferred_skills', ''))

    skill_score, matched_skills, missing_skills = match_set_score(user_skills, req_skills, pref_skills)
    semantic_text = ' '.join([
        user.get('full_name', '') if isinstance(user, dict) else getattr(user, 'full_name', ''),
        user.get('education', '') if isinstance(user, dict) else getattr(user, 'education', ''),
        user.get('profile_summary', '') if isinstance(user, dict) else getattr(user, 'profile_summary', ''),
        ' '.join(user_skills),
        ' '.join(user_interests),
    ])
    opp_text = ' '.join([
        opportunity.get('title', '') if isinstance(opportunity, dict) else getattr(opportunity, 'title', ''),
        opportunity.get('description', '') if isinstance(opportunity, dict) else getattr(opportunity, 'description', ''),
        opportunity.get('category', '') if isinstance(opportunity, dict) else getattr(opportunity, 'category', ''),
        ' '.join(req_skills),
        ' '.join(pref_skills),
    ])
    semantic_score = compute_semantic_similarity(semantic_text, opp_text)

    location_score = compute_location_score(
        user.get('location', '') if isinstance(user, dict) else getattr(user, 'location', ''),
        user.get('preferred_work_location', '') if isinstance(user, dict) else getattr(user, 'preferred_work_location', ''),
        opportunity.get('location', '') if isinstance(opportunity, dict) else getattr(opportunity, 'location', ''),
        bool(opportunity.get('remote_available', 0)) if isinstance(opportunity, dict) else bool(getattr(opportunity, 'remote_available', False)),
        opportunity.get('work_type', '') if isinstance(opportunity, dict) else getattr(opportunity, 'work_type', '')
    )

    experience_value = float(user.get('years_experience', 0) if isinstance(user, dict) else getattr(user, 'years_experience', 0) or 0)
    min_exp = float(opportunity.get('minimum_experience', 0) if isinstance(opportunity, dict) else getattr(opportunity, 'minimum_experience', 0) or 0)
    experience_score = compute_experience_score(experience_value, min_exp)

    availability_score = compute_availability_score(
        user.get('availability', '') if isinstance(user, dict) else getattr(user, 'availability', ''),
        opportunity.get('availability', '') if isinstance(opportunity, dict) else getattr(opportunity, 'availability', '')
    )

    interest_score = compute_interest_score(
        user_interests,
        opportunity.get('title', '') if isinstance(opportunity, dict) else getattr(opportunity, 'title', ''),
        opportunity.get('category', '') if isinstance(opportunity, dict) else getattr(opportunity, 'category', ''),
        opportunity.get('description', '') if isinstance(opportunity, dict) else getattr(opportunity, 'description', '')
    )

    final_score = (
        semantic_score * WEIGHTS['semantic'] +
        skill_score * WEIGHTS['skill'] +
        location_score * WEIGHTS['location'] +
        experience_score * WEIGHTS['experience'] +
        availability_score * WEIGHTS['availability'] +
        interest_score * WEIGHTS['interest']
    ) / 100
    final_score = max(0, min(100, round(final_score * 100, 2)))

    reasons = []
    if matched_skills:
        reasons.append(f"Matched your skills: {', '.join(matched_skills[:4])}.")
    if location_score >= 80:
        reasons.append('Your location is compatible with this opportunity.')
    if experience_score >= 80:
        reasons.append('Your experience satisfies the opportunity requirement.')
    if availability_score >= 80:
        reasons.append('Your availability aligns with the role or opportunity schedule.')
    if interest_score >= 70:
        reasons.append('Your interests align with the category and work style.')
    if missing_skills:
        reasons.append(f"The main gap is {', '.join(missing_skills[:3])}.")

    return {
        'score': final_score,
        'skill_score': round(skill_score, 2),
        'semantic_score': round(semantic_score, 2),
        'location_score': round(location_score, 2),
        'experience_score': round(experience_score, 2),
        'availability_score': round(availability_score, 2),
        'interest_score': round(interest_score, 2),
        'matched_skills': matched_skills,
        'missing_skills': missing_skills,
        'reasons': reasons,
    }
