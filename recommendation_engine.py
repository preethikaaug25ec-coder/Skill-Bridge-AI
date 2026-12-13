from collections import Counter

from database import execute, fetch_all, fetch_one, get_connection
from matching_engine import calculate_match, parse_list


def generate_recommendations_for_user(user_id):
    user = fetch_one('SELECT * FROM users WHERE id = ?', (user_id,))
    if not user:
        return []

    opportunities = fetch_all('SELECT * FROM opportunities ORDER BY id')
    results = []
    seen = []
    for opp in opportunities:
        user_dict = dict(user)
        match = calculate_match(user_dict, opp)
        match['opportunity_id'] = opp['id']
        match['title'] = opp['title']
        match['category'] = opp['category']
        match['organization'] = opp['organization']
        match['location'] = opp['location']
        match['work_type'] = opp['work_type']
        match['income_range'] = opp['income_range']
        match['description'] = opp['description']
        match['remote_available'] = opp['remote_available']
        match['application_deadline'] = opp['application_deadline']
        match['required_skills'] = parse_list(opp['required_skills'])
        match['preferred_skills'] = parse_list(opp['preferred_skills'])

        seen.append((match['score'], opp['id']))
        execute(
            '''
            INSERT INTO matches (user_id, opportunity_id, score, skill_score, semantic_score,
            location_score, experience_score, availability_score, interest_score,
            matched_skills, missing_skills, reasons)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''',
            (
                user_id,
                opp['id'],
                match['score'],
                match['skill_score'],
                match['semantic_score'],
                match['location_score'],
                match['experience_score'],
                match['availability_score'],
                match['interest_score'],
                ', '.join(match['matched_skills']),
                ', '.join(match['missing_skills']),
                ' | '.join(match['reasons']),
            )
        )
        # Update if already stored with current result.
        execute(
            '''
            UPDATE matches
            SET score = ?, skill_score = ?, semantic_score = ?, location_score = ?,
                experience_score = ?, availability_score = ?, interest_score = ?,
                matched_skills = ?, missing_skills = ?, reasons = ?, created_at = CURRENT_TIMESTAMP
            WHERE user_id = ? AND opportunity_id = ?
            ''',
            (
                match['score'],
                match['skill_score'],
                match['semantic_score'],
                match['location_score'],
                match['experience_score'],
                match['availability_score'],
                match['interest_score'],
                ', '.join(match['matched_skills']),
                ', '.join(match['missing_skills']),
                ' | '.join(match['reasons']),
                user_id,
                opp['id'],
            )
        )
        results.append({**opp, 'match': match})

    if results:
        results.sort(key=lambda item: item['match']['score'], reverse=True)
        execute(
            'INSERT INTO notifications (user_id, message, is_read) VALUES (?, ?, 0)',
            (user_id, f"{min(5, len(results))} new opportunities match your profile.")
        )

    return results


def get_recent_matches(user_id, limit=8):
    return fetch_all(
        '''
        SELECT m.*, o.title, o.category, o.organization, o.location, o.work_type, o.income_range
        FROM matches m
        JOIN opportunities o ON o.id = m.opportunity_id
        WHERE m.user_id = ?
        ORDER BY m.created_at DESC
        LIMIT ?
        ''',
        (user_id, limit)
    )


def get_skill_gap_plan(user_id):
    user = fetch_one('SELECT * FROM users WHERE id = ?', (user_id,))
    if not user:
        return {'current_skills': [], 'strong_areas': [], 'skills_to_develop': [], 'details': []}

    user_skills = parse_list(user['skills'])
    skill_counts = Counter()
    top_matches = fetch_all(
        '''
        SELECT matched_skills, missing_skills
        FROM matches
        WHERE user_id = ?
        ORDER BY score DESC
        LIMIT 10
        ''',
        (user_id,)
    )
    for row in top_matches:
        for skill in parse_list(row['matched_skills']):
            skill_counts[skill.strip()] += 2
        for skill in parse_list(row['missing_skills']):
            skill_counts[skill.strip()] += 1

    strong_areas = [skill for skill, _ in skill_counts.most_common(5)]
    skills_to_develop = []
    for row in top_matches:
        for skill in parse_list(row['missing_skills']):
            if skill and skill not in skills_to_develop:
                skills_to_develop.append(skill)

    if not skills_to_develop:
        skills_to_develop = ['Power BI', 'Communication', 'Statistics']

    details = []
    for skill in skills_to_develop[:5]:
        related = fetch_all(
            'SELECT id, title, category FROM opportunities WHERE required_skills LIKE ? OR preferred_skills LIKE ? LIMIT 3',
            (f'%{skill}%', f'%{skill}%')
        )
        if skill.lower() in {item.lower() for item in user_skills}:
            continue
        details.append({
            'skill': skill,
            'gap_level': 25 if skill not in strong_areas else 55,
            'why': f'{skill} is frequently listed for growth-oriented roles and training opportunities near your profile.',
            'related_opportunities': related,
            'action': f'Complete a beginner {skill} course and apply for relevant opportunities in your area.'
        })

    return {
        'current_skills': user_skills,
        'strong_areas': strong_areas[:5],
        'skills_to_develop': skills_to_develop[:5],
        'details': details,
    }


def get_user_dashboard_summary(user_id):
    user = fetch_one('SELECT * FROM users WHERE id = ?', (user_id,))
    if not user:
        return {'recommended': 0, 'saved': 0, 'applied': 0, 'skill_gaps': 0}
    recommended = fetch_all('SELECT COUNT(*) as count FROM matches WHERE user_id = ?', (user_id,))
    saved = fetch_all('SELECT COUNT(*) as count FROM saved_opportunities WHERE user_id = ?', (user_id,))
    applied = fetch_all('SELECT COUNT(*) as count FROM applications WHERE user_id = ?', (user_id,))
    skill_plan = get_skill_gap_plan(user_id)
    return {
        'recommended': recommended[0]['count'] if recommended else 0,
        'saved': saved[0]['count'] if saved else 0,
        'applied': applied[0]['count'] if applied else 0,
        'skill_gaps': len(skill_plan['skills_to_develop'])
    }


def get_user_opportunity_records(user_id):
    return fetch_all(
        '''
        SELECT s.id, s.opportunity_id, o.title, o.category, o.organization, o.location, s.saved_at
        FROM saved_opportunities s
        JOIN opportunities o ON o.id = s.opportunity_id
        WHERE s.user_id = ?
        ORDER BY s.saved_at DESC
        ''',
        (user_id,)
    )


def get_user_applications(user_id):
    return fetch_all(
        '''
        SELECT a.id, a.status, a.applied_at, o.title, o.category, o.organization, o.location, o.work_type
        FROM applications a
        JOIN opportunities o ON o.id = a.opportunity_id
        WHERE a.user_id = ?
        ORDER BY a.applied_at DESC
        ''',
        (user_id,)
    )
