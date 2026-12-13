from database import fetch_all, fetch_one


def get_admin_analytics():
    users = fetch_all('SELECT COUNT(*) as total FROM users')
    opportunities = fetch_all('SELECT COUNT(*) as total FROM opportunities')
    matches = fetch_all('SELECT COUNT(*) as total FROM matches')
    applications = fetch_all('SELECT COUNT(*) as total FROM applications')
    average_score = fetch_all('SELECT ROUND(AVG(score), 2) as avg FROM matches')

    most_requested_skills = fetch_all(
        '''
        SELECT skill, COUNT(*) as total
        FROM (
            SELECT skill FROM user_skills
            UNION ALL
            SELECT value as skill FROM (
                SELECT required_skills as value FROM opportunities
                UNION ALL
                SELECT preferred_skills as value FROM opportunities
            )
        )
        GROUP BY skill
        ORDER BY total DESC
        LIMIT 8
        '''
    )

    popular_categories = fetch_all(
        'SELECT category, COUNT(*) as total FROM opportunities GROUP BY category ORDER BY total DESC'
    )

    top_locations = fetch_all(
        'SELECT location, COUNT(*) as total FROM opportunities GROUP BY location ORDER BY total DESC LIMIT 8'
    )

    user_locations = fetch_all(
        'SELECT location, COUNT(*) as total FROM users GROUP BY location ORDER BY total DESC'
    )

    match_distribution = fetch_all(
        'SELECT CASE WHEN score >= 90 THEN "90+" WHEN score >= 75 THEN "75-89" WHEN score >= 60 THEN "60-74" ELSE "Below 60" END as bucket, COUNT(*) as total FROM matches GROUP BY bucket ORDER BY bucket'
    )

    status_distribution = fetch_all(
        'SELECT status, COUNT(*) as total FROM applications GROUP BY status ORDER BY total DESC'
    )

    top_matching_skills = fetch_all(
        '''
        SELECT TRIM(value) as skill, COUNT(*) as total
        FROM (
            SELECT matched_skills as value FROM matches
        )
        GROUP BY TRIM(value)
        ORDER BY total DESC
        LIMIT 8
        '''
    )

    missing_skills = fetch_all(
        '''
        SELECT TRIM(value) as skill, COUNT(*) as total
        FROM (
            SELECT missing_skills as value FROM matches
        )
        GROUP BY TRIM(value)
        ORDER BY total DESC
        LIMIT 8
        '''
    )

    return {
        'total_users': users[0]['total'] if users else 0,
        'total_opportunities': opportunities[0]['total'] if opportunities else 0,
        'total_matches': matches[0]['total'] if matches else 0,
        'applications': applications[0]['total'] if applications else 0,
        'average_match_score': average_score[0]['avg'] if average_score and average_score[0]['avg'] is not None else 0,
        'most_requested_skills': most_requested_skills,
        'popular_categories': popular_categories,
        'top_locations': top_locations,
        'user_locations': user_locations,
        'match_distribution': match_distribution,
        'status_distribution': status_distribution,
        'top_matching_skills': top_matching_skills,
        'missing_skills': missing_skills,
    }


def get_insights():
    analytics = get_admin_analytics()
    insights = []
    if analytics['top_matching_skills']:
        top_skill = analytics['top_matching_skills'][0]['skill']
        insights.append(f'{top_skill} is one of the most frequently matched skills.')
    if analytics['missing_skills']:
        gap = analytics['missing_skills'][0]['skill']
        insights.append(f'{gap} appears as a common missing skill in recommended opportunities.')
    if analytics['popular_categories']:
        category = analytics['popular_categories'][0]['category']
        insights.append(f'{category} is currently the most popular opportunity category.')
    return insights
