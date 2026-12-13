# SkillBridgeAI

## Project name
SkillBridgeAI

## Problem statement
Informal workers, early-stage entrepreneurs, students, and local job seekers often struggle to discover opportunities that match their skills, location, education, and availability. Many opportunities are available locally, but the discovery process is fragmented and lacks explainability.

## Solution
SkillBridgeAI is a local Flask-based recommendation prototype that creates a user profile, computes hybrid match scores using lightweight ML techniques, ranks opportunities, and explains each result using actual matching factors. It also identifies missing skills and suggests next actions.

## Features
- Personalized onboarding/profile creation
- Local SQLite database with demo data
- Hybrid ML matching engine using TF-IDF + skill/location/experience/availability/interest factors
- Explainable recommendation cards and detail pages
- Save and apply tracking
- Skill growth planner and skill gap detection
- Notifications and admin analytics dashboard
- Local prototype designed for hackathon demo sessions

## ML approach
This prototype implements a hybrid recommendation approach:
- TF-IDF + cosine similarity for semantic alignment between user interests/profile text and opportunity text
- Skill overlap and category alignment
- Location compatibility
- Experience compatibility
- Availability compatibility
- Interest similarity
- Weighted final score normalized to 0-100

Matching formula:
- Semantic similarity: 30%
- Skill match: 25%
- Location match: 15%
- Experience match: 10%
- Availability match: 10%
- Interest match: 10%

## Architecture
- Flask app and routes in `app.py`
- Config in `config.py`
- SQLite database layer in `database.py`
- Recommendation logic in `matching_engine.py` and `recommendation_engine.py`
- Seed data in `seed_data.py`
- Analytics in `analytics.py`
- Templates in `templates/`
- Styling in `static/css/style.css`
- Client-side behavior in `static/js/app.js`

## Tech stack
- Python
- Flask
- SQLite
- scikit-learn
- HTML
- CSS
- JavaScript

## Database design
Tables include:
- users
- skills
- opportunities
- user_skills
- matches
- saved_opportunities
- applications
- notifications
- skill_gap_logs

## Screenshots
Add screenshots here after running the app locally.

## How to run
1. Open a terminal in the project folder.
2. Create a virtual environment if desired.
3. Install dependencies:
   pip install -r requirements.txt
4. Start the app:
   python app.py
5. Visit: http://localhost:5000/

## Demo instructions
- Open the landing page.
- Click one of the Demo Profile buttons.
- Review the recommended opportunities.
- Open a detailed opportunity card.
- Save and apply for a role.
- Visit Skill Growth and Admin to review insights.

## Future improvements
- Real user authentication
- More advanced profile editing
- Deeper recommendation tuning
- Exportable analytics and reports
- Better admin CRUD experience

## SDG alignment
- SDG 1: No Poverty
- SDG 8: Decent Work and Economic Growth

## Local prototype note
This is a local prototype created for demonstration purposes using explainable hybrid recommendation methods and SQLite. It intentionally runs without external cloud services or paid APIs.
