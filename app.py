import os
from datetime import datetime

from flask import Flask, jsonify, redirect, render_template, request, session, url_for

from analytics import get_admin_analytics, get_insights
from config import DATABASE_PATH, DEBUG, SECRET_KEY
from database import execute, fetch_all, fetch_one, get_connection, init_db
from matching_engine import calculate_match, parse_list
from recommendation_engine import (
    generate_recommendations_for_user,
    get_recent_matches,
    get_skill_gap_plan,
    get_user_applications,
    get_user_dashboard_summary,
    get_user_opportunity_records,
)
from seed_data import get_demo_profile, seed_demo_data

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.config['DEBUG'] = DEBUG


@app.before_request
def ensure_demo_seed():
    init_db()
    seed_demo_data()


@app.context_processor
def inject_globals():
    return {
        'current_year': datetime.now().year,
        'app_name': 'SkillBridgeAI',
    }


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/onboarding', methods=['GET', 'POST'])
def onboarding():
    if request.method == 'POST':
        data = request.form
        skills = ', '.join([s.strip() for s in data.get('skills', '').split(',') if s.strip()])
        interests = ', '.join([s.strip() for s in data.get('interests', '').split(',') if s.strip()])
        profile_summary = data.get('profile_summary', '')

        required = [
            data.get('full_name'), data.get('location'), data.get('education'),
            data.get('availability')
        ]
        if any(not value for value in required):
            return render_template('onboarding.html', error='Please complete the required profile fields.')

        conn = get_connection()
        try:
            cur = conn.execute(
                '''
                INSERT INTO users (
                    full_name, age, education, location, preferred_work_location,
                    skills, experience_level, years_experience, availability, interests,
                    opportunity_preference, expected_income, work_type, profile_summary
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''',
                (
                    data.get('full_name'), data.get('age'), data.get('education'), data.get('location'),
                    data.get('preferred_work_location', data.get('location')), skills, data.get('experience_level'),
                    float(data.get('years_experience') or 0), data.get('availability'), interests,
                    data.get('opportunity_preference'), data.get('expected_income'), data.get('work_type'), profile_summary
                )
            )
            user_id = cur.lastrowid
            for skill in parse_list(skills):
                conn.execute('INSERT OR IGNORE INTO user_skills (user_id, skill) VALUES (?, ?)', (user_id, skill))
            conn.commit()
            session['user_id'] = user_id
            return redirect(url_for('dashboard'))
        finally:
            conn.close()
    return render_template('onboarding.html')


@app.route('/dashboard')
def dashboard():
    user_id = session.get('user_id') or 1
    user = fetch_one('SELECT * FROM users WHERE id = ?', (user_id,))
    if not user:
        return redirect(url_for('onboarding'))
    matches = generate_recommendations_for_user(user_id)[:6]
    summary = get_user_dashboard_summary(user_id)
    return render_template('dashboard.html', user=user, matches=matches, summary=summary)


@app.route('/profile')
def profile():
    user_id = session.get('user_id') or 1
    user = fetch_one('SELECT * FROM users WHERE id = ?', (user_id,))
    if not user:
        return redirect(url_for('onboarding'))
    return render_template('profile.html', user=user)


@app.route('/opportunities')
def opportunities():
    user_id = session.get('user_id') or 1
    query = request.args.get('q', '')
    category = request.args.get('category', '')
    location = request.args.get('location', '')
    work_type = request.args.get('work_type', '')
    min_score = request.args.get('min_score', '0')
    experience = request.args.get('experience', '')
    skills = request.args.get('skills', '')
    income = request.args.get('income', '')

    where = []
    params = []
    if query:
        where.append('(title LIKE ? OR description LIKE ? OR organization LIKE ? OR category LIKE ?)')
        like = f'%{query}%'
        params.extend([like, like, like, like])
    if category:
        where.append('category = ?')
        params.append(category)
    if location:
        where.append('location = ?')
        params.append(location)
    if work_type:
        where.append('work_type = ?')
        params.append(work_type)
    if experience:
        where.append('minimum_experience <= ?')
        params.append(experience)
    if income:
        where.append('income_range LIKE ?')
        params.append(f'%{income}%')
    if skills:
        skill_like = f'%{skills}%'
        where.append('(required_skills LIKE ? OR preferred_skills LIKE ?)')
        params.extend([skill_like, skill_like])

    sql = 'SELECT * FROM opportunities'
    if where:
        sql += ' WHERE ' + ' AND '.join(where)
    sql += ' ORDER BY id DESC'
    rows = fetch_all(sql, tuple(params))

    user = fetch_one('SELECT * FROM users WHERE id = ?', (user_id,))
    matches = []
    if user:
        for opp in rows:
            result = calculate_match(dict(user), opp)
            if result['score'] >= float(min_score or 0):
                matches.append({**opp, 'match': result})
        matches.sort(key=lambda item: item['match']['score'], reverse=True)

    return render_template('opportunities.html', opportunities=matches, query=query, total=len(matches))


@app.route('/opportunity/<int:opportunity_id>')
def opportunity_detail(opportunity_id):
    user_id = session.get('user_id') or 1
    user = fetch_one('SELECT * FROM users WHERE id = ?', (user_id,))
    opp = fetch_one('SELECT * FROM opportunities WHERE id = ?', (opportunity_id,))
    if not opp:
        return render_template('opportunity_detail.html', error='Opportunity not found.'), 404
    match = calculate_match(dict(user), opp) if user else {}
    save_exists = fetch_one('SELECT id FROM saved_opportunities WHERE user_id = ? AND opportunity_id = ?', (user_id, opportunity_id))
    return render_template('opportunity_detail.html', opportunity=opp, match=match, saved=bool(save_exists))


@app.route('/match')
def match_view():
    user_id = session.get('user_id') or 1
    user = fetch_one('SELECT * FROM users WHERE id = ?', (user_id,))
    if not user:
        return redirect(url_for('onboarding'))
    matches = generate_recommendations_for_user(user_id)
    return render_template('dashboard.html', user=user, matches=matches[:8], summary=get_user_dashboard_summary(user_id))


@app.route('/save/<int:opportunity_id>', methods=['POST'])
def save_opportunity(opportunity_id):
    user_id = session.get('user_id') or 1
    existing = fetch_one('SELECT id FROM saved_opportunities WHERE user_id = ? AND opportunity_id = ?', (user_id, opportunity_id))
    if not existing:
        execute('INSERT INTO saved_opportunities (user_id, opportunity_id) VALUES (?, ?)', (user_id, opportunity_id))
        execute('INSERT INTO notifications (user_id, message, is_read) VALUES (?, ?, 0)', (user_id, 'Opportunity saved to your shortlist.'))
    return redirect(request.referrer or url_for('dashboard'))


@app.route('/apply/<int:opportunity_id>', methods=['POST'])
def apply_opportunity(opportunity_id):
    user_id = session.get('user_id') or 1
    existing = fetch_one('SELECT id FROM applications WHERE user_id = ? AND opportunity_id = ?', (user_id, opportunity_id))
    if not existing:
        execute('INSERT INTO applications (user_id, opportunity_id, status) VALUES (?, ?, ?) ', (user_id, opportunity_id, 'Applied'))
        execute('INSERT INTO notifications (user_id, message, is_read) VALUES (?, ?, 0)', (user_id, 'Your application was submitted successfully.'))
    return redirect(request.referrer or url_for('applications'))


@app.route('/applications')
def applications():
    user_id = session.get('user_id') or 1
    applications = get_user_applications(user_id)
    saved = get_user_opportunity_records(user_id)
    return render_template('applications.html', applications=applications, saved=saved)


@app.route('/skills')
def skill_growth():
    user_id = session.get('user_id') or 1
    plan = get_skill_gap_plan(user_id)
    return render_template('skill_gap.html', plan=plan)


@app.route('/notifications')
def notifications_page():
    user_id = session.get('user_id') or 1
    rows = fetch_all('SELECT * FROM notifications WHERE user_id = ? ORDER BY created_at DESC', (user_id,))
    return render_template('notifications.html', notifications=rows)


@app.route('/api/notifications')
def api_notifications():
    user_id = session.get('user_id') or 1
    rows = fetch_all('SELECT * FROM notifications WHERE user_id = ? ORDER BY created_at DESC LIMIT 10', (user_id,))
    unread = fetch_all('SELECT COUNT(*) as total FROM notifications WHERE user_id = ? AND is_read = 0', (user_id,))
    return jsonify({'notifications': rows, 'unread_count': unread[0]['total'] if unread else 0})


@app.route('/admin')
def admin_dashboard():
    data = get_admin_analytics()
    insights = get_insights()
    return render_template('admin_dashboard.html', analytics=data, insights=insights)


@app.route('/admin/opportunities')
def admin_opportunities():
    rows = fetch_all('SELECT * FROM opportunities ORDER BY id DESC')
    return render_template('admin_opportunities.html', opportunities=rows)


@app.route('/admin/opportunity/add', methods=['POST'])
def admin_add_opportunity():
    data = request.form
    execute(
        '''
        INSERT INTO opportunities (
            title, category, organization, description, location, remote_available,
            required_skills, preferred_skills, minimum_experience, education_requirement,
            availability, income_range, eligibility, benefits, application_deadline,
            contact_info, work_type
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''',
        (
            data.get('title'), data.get('category'), data.get('organization'), data.get('description'),
            data.get('location'), 1 if data.get('remote_available') == 'on' else 0,
            data.get('required_skills'), data.get('preferred_skills'), int(data.get('minimum_experience') or 0),
            data.get('education_requirement'), data.get('availability'), data.get('income_range'),
            data.get('eligibility'), data.get('benefits'), data.get('application_deadline'),
            data.get('contact_info'), data.get('work_type')
        )
    )
    return redirect(url_for('admin_opportunities'))


@app.route('/admin/opportunity/edit/<int:opportunity_id>', methods=['POST'])
def admin_edit_opportunity(opportunity_id):
    data = request.form
    execute(
        '''
        UPDATE opportunities SET
            title = ?, category = ?, organization = ?, description = ?, location = ?,
            remote_available = ?, required_skills = ?, preferred_skills = ?, minimum_experience = ?,
            education_requirement = ?, availability = ?, income_range = ?, eligibility = ?,
            benefits = ?, application_deadline = ?, contact_info = ?, work_type = ?
        WHERE id = ?
        ''',
        (
            data.get('title'), data.get('category'), data.get('organization'), data.get('description'),
            data.get('location'), 1 if data.get('remote_available') == 'on' else 0,
            data.get('required_skills'), data.get('preferred_skills'), int(data.get('minimum_experience') or 0),
            data.get('education_requirement'), data.get('availability'), data.get('income_range'),
            data.get('eligibility'), data.get('benefits'), data.get('application_deadline'),
            data.get('contact_info'), data.get('work_type'), opportunity_id
        )
    )
    return redirect(url_for('admin_opportunities'))


@app.route('/admin/opportunity/delete/<int:opportunity_id>', methods=['POST'])
def admin_delete_opportunity(opportunity_id):
    execute('DELETE FROM opportunities WHERE id = ?', (opportunity_id,))
    return redirect(url_for('admin_opportunities'))


@app.route('/admin/analytics')
def admin_analytics():
    data = get_admin_analytics()
    return render_template('admin_analytics.html', analytics=data, insights=get_insights())


@app.route('/demo/<slug>')
def demo_profile(slug):
    profile = get_demo_profile(slug)
    if not profile:
        return redirect(url_for('index'))
    session['user_id'] = profile['id']
    return redirect(url_for('dashboard'))


@app.errorhandler(404)
def page_not_found(e):
    return render_template('index.html', error='Page not found.'), 404


if __name__ == '__main__':
    init_db()
    seed_demo_data()
    app.run(host='0.0.0.0', port=5000, debug=True)
