import json
from database import execute, fetch_all, fetch_one, get_connection


def build_opportunities():
    return [
        {
            'title': 'Junior Data Analyst', 'category': 'Employment', 'organization': 'District Skill Hub',
            'description': 'Support data collection, reporting, and trend analysis for local civic and enterprise initiatives.',
            'location': 'Tirunelveli', 'remote_available': 0, 'required_skills': 'Python, SQL, Excel',
            'preferred_skills': 'Power BI, Data Analysis', 'minimum_experience': 0, 'education_requirement': 'B.E./B.Sc./Diploma',
            'availability': 'Full-time', 'income_range': '₹12,000 - ₹18,000', 'eligibility': 'Open to local residents with basic analytics interest',
            'benefits': 'Training support, stipend, internship pathway', 'application_deadline': '2026-10-15',
            'contact_info': 'hr@skillhub.local', 'work_type': 'Local'
        },
        {
            'title': 'SQL Trainee', 'category': 'Training', 'organization': 'Madurai Tech Academy',
            'description': 'Learn SQL fundamentals, report writing, and database basics.',
            'location': 'Madurai', 'remote_available': 1, 'required_skills': 'SQL',
            'preferred_skills': 'Excel, Communication', 'minimum_experience': 0, 'education_requirement': '12th Pass',
            'availability': 'Part-time', 'income_range': '₹8,000 - ₹12,000', 'eligibility': 'Beginner friendly',
            'benefits': 'Placement assistance and capstone project', 'application_deadline': '2026-10-02',
            'contact_info': 'academy@madurai.local', 'work_type': 'Remote'
        },
        {
            'title': 'Python Intern', 'category': 'Employment', 'organization': 'Nellai Digital Works',
            'description': 'Work on small Python automation, data cleaning, and backend tasks.',
            'location': 'Tirunelveli', 'remote_available': 1, 'required_skills': 'Python',
            'preferred_skills': 'SQL, Communication', 'minimum_experience': 0, 'education_requirement': 'Diploma/Graduation',
            'availability': 'Full-time', 'income_range': '₹10,000 - ₹15,000', 'eligibility': 'Students and recent graduates preferred',
            'benefits': 'Learning stipend and mentorship', 'application_deadline': '2026-09-30',
            'contact_info': 'careers@digitalworks.local', 'work_type': 'Remote'
        },
        {
            'title': 'Data Entry Assistant', 'category': 'Employment', 'organization': 'Tamilnadu Support Desk',
            'description': 'Handle spreadsheets, records, and basic data processing tasks.',
            'location': 'Tirunelveli', 'remote_available': 0, 'required_skills': 'Excel, Data Entry',
            'preferred_skills': 'Communication', 'minimum_experience': 0, 'education_requirement': '12th Pass',
            'availability': 'Full-time', 'income_range': '₹9,000 - ₹14,000', 'eligibility': 'Fast typing and accuracy required',
            'benefits': 'Transport allowance and onboarding support', 'application_deadline': '2026-10-12',
            'contact_info': 'support@tnsupport.local', 'work_type': 'Local'
        },
        {
            'title': 'Power BI Training', 'category': 'Training', 'organization': 'Local Growth Academy',
            'description': 'Hands-on training on dashboards, reporting, and business insights.',
            'location': 'Tirunelveli', 'remote_available': 1, 'required_skills': 'Excel',
            'preferred_skills': 'Power BI, Data Analysis', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Part-time', 'income_range': '₹5,000 - ₹7,000', 'eligibility': 'Open to learners preparing for analyst roles',
            'benefits': 'Certificate, project portfolio', 'application_deadline': '2026-10-20',
            'contact_info': 'training@growthacademy.local', 'work_type': 'Remote'
        },
        {
            'title': 'Customer Support Executive', 'category': 'Employment', 'organization': 'CareNet Services',
            'description': 'Handle customer queries, onboarding, and service coordination.',
            'location': 'Madurai', 'remote_available': 0, 'required_skills': 'Communication, Customer Service',
            'preferred_skills': 'Excel', 'minimum_experience': 1, 'education_requirement': '12th Pass',
            'availability': 'Full-time', 'income_range': '₹11,000 - ₹16,000', 'eligibility': 'Good communication and empathy',
            'benefits': 'Performance bonus and role growth', 'application_deadline': '2026-10-08',
            'contact_info': 'jobs@carenet.local', 'work_type': 'Local'
        },
        {
            'title': 'Accounts Assistant', 'category': 'Employment', 'organization': 'Rural Finance Network',
            'description': 'Support invoice tracking, ledger entries, and basic accounting records.',
            'location': 'Tirunelveli', 'remote_available': 0, 'required_skills': 'Excel',
            'preferred_skills': 'Communication', 'minimum_experience': 1, 'education_requirement': '12th Pass',
            'availability': 'Full-time', 'income_range': '₹10,000 - ₹15,000', 'eligibility': 'Candidates with basic accounting knowledge preferred',
            'benefits': 'Friendly work culture and monthly review', 'application_deadline': '2026-10-18',
            'contact_info': 'accounts@ruralfinance.local', 'work_type': 'Local'
        },
        {
            'title': 'Electrical Technician', 'category': 'Employment', 'organization': 'PowerGrid Services',
            'description': 'Install and repair electrical circuits, wiring, and safety systems.',
            'location': 'Madurai', 'remote_available': 0, 'required_skills': 'Electrical Repair, Wiring, Maintenance',
            'preferred_skills': 'Safety, Troubleshooting', 'minimum_experience': 2, 'education_requirement': 'ITI/Diploma',
            'availability': 'Full-time', 'income_range': '₹15,000 - ₹22,000', 'eligibility': 'Hands-on electrical work experience required',
            'benefits': 'Field allowances and skill certification', 'application_deadline': '2026-09-28',
            'contact_info': 'tech@powergrid.local', 'work_type': 'Local'
        },
        {
            'title': 'Field Technician', 'category': 'Employment', 'organization': 'ServiceLink India',
            'description': 'Visit repair sites, diagnose issues, and provide maintenance support for local clients.',
            'location': 'Madurai', 'remote_available': 0, 'required_skills': 'Maintenance, Troubleshooting',
            'preferred_skills': 'Electrical Repair', 'minimum_experience': 1, 'education_requirement': 'ITI',
            'availability': 'Full-time', 'income_range': '₹14,000 - ₹20,000', 'eligibility': 'Local travel and field readiness',
            'benefits': 'Travel allowance and upskilling', 'application_deadline': '2026-10-05',
            'contact_info': 'field@servicelink.local', 'work_type': 'Local'
        },
        {
            'title': 'Tailoring Assistant', 'category': 'Employment', 'organization': 'StitchWorks Unit',
            'description': 'Support garment cutting, fitting, and finishing work in a tailoring unit.',
            'location': 'Tirunelveli', 'remote_available': 0, 'required_skills': 'Tailoring, Embroidery',
            'preferred_skills': 'Customer Service', 'minimum_experience': 1, 'education_requirement': '12th Pass',
            'availability': 'Full-time', 'income_range': '₹9,000 - ₹13,000', 'eligibility': 'Need sewing and finishing skills',
            'benefits': 'Learning stipend and purchase support', 'application_deadline': '2026-10-09',
            'contact_info': 'stitch@stitchworks.local', 'work_type': 'Local'
        },
        {
            'title': 'Sales Associate', 'category': 'Employment', 'organization': 'LocalMart Retail',
            'description': 'Support sales floor, product display, and customer service.',
            'location': 'Tirunelveli', 'remote_available': 0, 'required_skills': 'Communication, Sales',
            'preferred_skills': 'Customer Service', 'minimum_experience': 0, 'education_requirement': '12th Pass',
            'availability': 'Part-time', 'income_range': '₹8,000 - ₹12,000', 'eligibility': 'Friendly and customer-focused attitude',
            'benefits': 'Incentives and learning support', 'application_deadline': '2026-10-04',
            'contact_info': 'jobs@localmart.local', 'work_type': 'Local'
        },
        {
            'title': 'Python Fundamentals Training', 'category': 'Training', 'organization': 'Digital Skills Collective',
            'description': 'A beginner-friendly Python course with practical exercises and projects.',
            'location': 'Tirunelveli', 'remote_available': 1, 'required_skills': 'Python',
            'preferred_skills': 'Problem Solving', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Part-time', 'income_range': '₹3,000 - ₹6,000', 'eligibility': 'No prior experience required',
            'benefits': 'Certificate and portfolio guidance', 'application_deadline': '2026-11-01',
            'contact_info': 'hello@digitalskills.local', 'work_type': 'Remote'
        },
        {
            'title': 'Digital Marketing Training', 'category': 'Training', 'organization': 'Rural Reach Institute',
            'description': 'Learn social media promotion, local outreach, and brand growth strategies.',
            'location': 'Madurai', 'remote_available': 1, 'required_skills': 'Communication, Marketing',
            'preferred_skills': 'Social Media', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Part-time', 'income_range': '₹4,000 - ₹7,000', 'eligibility': 'Open to youth and micro-entrepreneurs',
            'benefits': 'Hands-on assignments and community network', 'application_deadline': '2026-10-21',
            'contact_info': 'support@ruralreach.local', 'work_type': 'Remote'
        },
        {
            'title': 'Spoken English Training', 'category': 'Training', 'organization': 'Young Voices Foundation',
            'description': 'Improve spoken communication and interview confidence for jobs and business.',
            'location': 'Tirunelveli', 'remote_available': 1, 'required_skills': 'Communication',
            'preferred_skills': 'Confidence', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Part-time', 'income_range': '₹2,500 - ₹5,000', 'eligibility': 'No prior certification needed',
            'benefits': 'Conversation practice and course completion certificate', 'application_deadline': '2026-10-30',
            'contact_info': 'contact@youngvoices.local', 'work_type': 'Remote'
        },
        {
            'title': 'Entrepreneurship Bootcamp', 'category': 'Training', 'organization': 'Startup Circle South',
            'description': 'Learn business planning, service design, and market basics.',
            'location': 'Madurai', 'remote_available': 1, 'required_skills': 'Business Planning',
            'preferred_skills': 'Communication', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Full-time', 'income_range': '₹6,000 - ₹9,000', 'eligibility': 'Aspiring entrepreneurs and students',
            'benefits': 'Mentorship and pitch opportunities', 'application_deadline': '2026-10-17',
            'contact_info': 'bootcamp@startupcircle.local', 'work_type': 'Remote'
        },
        {
            'title': 'Electrical Skill Development', 'category': 'Training', 'organization': 'Rural Skills Institute',
            'description': 'Upgrade wiring, safety, and equipment maintenance skills.',
            'location': 'Madurai', 'remote_available': 0, 'required_skills': 'Electrical Repair, Wiring',
            'preferred_skills': 'Maintenance', 'minimum_experience': 0, 'education_requirement': 'ITI or equivalent',
            'availability': 'Full-time', 'income_range': '₹4,000 - ₹8,000', 'eligibility': 'Candidates with practical repair interest',
            'benefits': 'Hands-on kit, industrial exposure', 'application_deadline': '2026-11-02',
            'contact_info': 'training@ruralskills.local', 'work_type': 'Local'
        },
        {
            'title': 'Tailoring Skill Development', 'category': 'Training', 'organization': 'Nellai Fashion Academy',
            'description': 'Develop garment design, stitching, and finishing capabilities for home businesses.',
            'location': 'Tirunelveli', 'remote_available': 0, 'required_skills': 'Tailoring, Embroidery',
            'preferred_skills': 'Customer Service', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Part-time', 'income_range': '₹3,500 - ₹6,000', 'eligibility': 'Suitable for women and youth interested in tailoring',
            'benefits': 'Materials support and job placement help', 'application_deadline': '2026-10-29',
            'contact_info': 'academy@fashionhub.local', 'work_type': 'Local'
        },
        {
            'title': 'Home-Based Tailoring Business', 'category': 'Entrepreneurship', 'organization': 'Women Micro Business Support',
            'description': 'Start a small tailoring and embroidery service from home for local orders.',
            'location': 'Tirunelveli', 'remote_available': 1, 'required_skills': 'Tailoring, Embroidery',
            'preferred_skills': 'Customer Service, Marketing', 'minimum_experience': 1, 'education_requirement': 'Open',
            'availability': 'Flexible', 'income_range': '₹8,000 - ₹25,000', 'eligibility': 'Suitable for home-based business',
            'benefits': 'Starter kit and business guidance', 'application_deadline': '2026-11-08',
            'contact_info': 'microbiz@womensupport.local', 'work_type': 'Remote'
        },
        {
            'title': 'Local Food Delivery Business', 'category': 'Entrepreneurship', 'organization': 'Community Growth Hub',
            'description': 'Launch a small local food delivery or pickup service with neighborhood reach.',
            'location': 'Madurai', 'remote_available': 0, 'required_skills': 'Communication, Sales',
            'preferred_skills': 'Marketing', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Flexible', 'income_range': '₹10,000 - ₹30,000', 'eligibility': 'Interested in self-employment',
            'benefits': 'Local market linkages and business mentor support', 'application_deadline': '2026-10-26',
            'contact_info': 'hub@communitygrowth.local', 'work_type': 'Local'
        },
        {
            'title': 'Mobile Repair Service', 'category': 'Entrepreneurship', 'organization': 'Rural Service Network',
            'description': 'Set up a neighborhood mobile repair and accessory service.',
            'location': 'Madurai', 'remote_available': 0, 'required_skills': 'Maintenance, Troubleshooting',
            'preferred_skills': 'Electrical Repair', 'minimum_experience': 1, 'education_requirement': 'ITI or practical experience',
            'availability': 'Flexible', 'income_range': '₹12,000 - ₹35,000', 'eligibility': 'Hands-on repair skills required',
            'benefits': 'Micro-grant guidance and tool support', 'application_deadline': '2026-11-15',
            'contact_info': 'repair@ruralsvc.local', 'work_type': 'Local'
        },
        {
            'title': 'Freelance Data Entry Service', 'category': 'Entrepreneurship', 'organization': 'Self-Employment Support Cell',
            'description': 'Offer local and online data entry, spreadsheet formatting, and form processing.',
            'location': 'Tirunelveli', 'remote_available': 1, 'required_skills': 'Excel, Data Entry',
            'preferred_skills': 'Communication', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Flexible', 'income_range': '₹7,000 - ₹18,000', 'eligibility': 'Good typing and organizational skills',
            'benefits': 'Market linkage and digital onboarding support', 'application_deadline': '2026-11-06',
            'contact_info': 'freelance@selfemp.local', 'work_type': 'Remote'
        },
        {
            'title': 'Digital Marketing Micro Business', 'category': 'Entrepreneurship', 'organization': 'Local Growth Chamber',
            'description': 'Create local marketing packages for shops, clinics, and home service providers.',
            'location': 'Tirunelveli', 'remote_available': 1, 'required_skills': 'Digital Marketing, Communication',
            'preferred_skills': 'Social Media', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Flexible', 'income_range': '₹10,000 - ₹28,000', 'eligibility': 'Any one with digital flair and communication skills',
            'benefits': 'Mentorship and starter campaign kit', 'application_deadline': '2026-11-10',
            'contact_info': 'micro@localgrowth.local', 'work_type': 'Remote'
        },
        {
            'title': 'Skill Development Program', 'category': 'Local Support', 'organization': 'District Livelihood Mission',
            'description': 'Find free or subsidized vocational training aligned with local market demand.',
            'location': 'Tirunelveli', 'remote_available': 1, 'required_skills': 'Communication',
            'preferred_skills': 'Skill Development', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Full-time', 'income_range': '₹0 - ₹5,000', 'eligibility': 'Open to youth and workers',
            'benefits': 'Subsidized enrollment and placement pathways', 'application_deadline': '2026-09-25',
            'contact_info': 'support@livelihoodmission.local', 'work_type': 'Remote'
        },
        {
            'title': 'Women Entrepreneurship Support', 'category': 'Local Support', 'organization': 'SheWorks Collective',
            'description': 'Support women-led home businesses, tailoring, food units, and micro enterprises.',
            'location': 'Tirunelveli', 'remote_available': 1, 'required_skills': 'Communication, Business Planning',
            'preferred_skills': 'Tailoring', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Flexible', 'income_range': '₹0 - ₹7,000', 'eligibility': 'Women entrepreneurs and aspiring founders',
            'benefits': 'Mentoring and small grants guidance', 'application_deadline': '2026-10-11',
            'contact_info': 'sheworks@collective.local', 'work_type': 'Remote'
        },
        {
            'title': 'Youth Employment Program', 'category': 'Local Support', 'organization': 'Rural Youth Connector',
            'description': 'Access local job drives, placement support, and career readiness training.',
            'location': 'Madurai', 'remote_available': 1, 'required_skills': 'Communication',
            'preferred_skills': 'Interview Skills', 'minimum_experience': 0, 'education_requirement': '12th Pass',
            'availability': 'Full-time', 'income_range': '₹0 - ₹4,000', 'eligibility': 'Young job seekers and students',
            'benefits': 'Career guidance and referrals', 'application_deadline': '2026-10-13',
            'contact_info': 'youth@ruralconnector.local', 'work_type': 'Remote'
        },
        {
            'title': 'Small Business Guidance', 'category': 'Local Support', 'organization': 'Local Enterprise Mentor Network',
            'description': 'Get planning support, micro-enterprise mentoring, and market access guidance.',
            'location': 'Tirunelveli', 'remote_available': 1, 'required_skills': 'Business Planning',
            'preferred_skills': 'Communication', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Flexible', 'income_range': '₹0 - ₹5,000', 'eligibility': 'New or early stage micro businesses',
            'benefits': 'Mentor connect and action plan templates', 'application_deadline': '2026-10-19',
            'contact_info': 'mentor@enterprisehub.local', 'work_type': 'Remote'
        },
        {
            'title': 'Digital Literacy Program', 'category': 'Local Support', 'organization': 'Connected Villages Network',
            'description': 'Learn smartphone use, online forms, and digital services for daily livelihoods.',
            'location': 'Madurai', 'remote_available': 1, 'required_skills': 'Communication',
            'preferred_skills': 'Digital Literacy', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Part-time', 'income_range': '₹0 - ₹3,000', 'eligibility': 'Open to local residents seeking digital access',
            'benefits': 'Hands-on digital coaching and public service help', 'application_deadline': '2026-10-22',
            'contact_info': 'digital@connectedvillages.local', 'work_type': 'Remote'
        },
        {
            'title': 'Business Registration Support', 'category': 'Local Support', 'organization': 'Local StartUp Help Desk',
            'description': 'Get help understanding licenses, local forms, and startup documentation for services.',
            'location': 'Madurai', 'remote_available': 1, 'required_skills': 'Business Planning',
            'preferred_skills': 'Communication', 'minimum_experience': 0, 'education_requirement': 'Open',
            'availability': 'Flexible', 'income_range': '₹0 - ₹6,000', 'eligibility': 'Opening a new micro business',
            'benefits': 'Documentation support and business readiness review', 'application_deadline': '2026-11-03',
            'contact_info': 'hello@startuphelp.local', 'work_type': 'Remote'
        }
    ]


def demo_users():
    return [
        {
            'full_name': 'Priya', 'age': 23, 'education': 'B.E.', 'location': 'Tirunelveli',
            'preferred_work_location': 'Tirunelveli', 'skills': 'Python, SQL, Excel, Communication',
            'experience_level': 'Beginner', 'years_experience': 1, 'availability': 'Full-time',
            'interests': 'Data Analytics, Technology', 'opportunity_preference': 'Employment', 'expected_income': '₹12,000 - ₹18,000',
            'work_type': 'Local', 'profile_summary': 'Interested in data and analyst roles with local employers.'
        },
        {
            'full_name': 'Arun', 'age': 26, 'education': 'ITI', 'location': 'Madurai',
            'preferred_work_location': 'Madurai', 'skills': 'Electrical Repair, Wiring, Maintenance',
            'experience_level': 'Intermediate', 'years_experience': 2, 'availability': 'Full-time',
            'interests': 'Electrical Services', 'opportunity_preference': 'Employment', 'expected_income': '₹15,000 - ₹20,000',
            'work_type': 'Local', 'profile_summary': 'Skilled in electrical repair and maintenance work.'
        },
        {
            'full_name': 'Meena', 'age': 29, 'education': '12th', 'location': 'Tirunelveli',
            'preferred_work_location': 'Tirunelveli', 'skills': 'Tailoring, Embroidery, Customer Service',
            'experience_level': 'Intermediate', 'years_experience': 3, 'availability': 'Full-time',
            'interests': 'Textile, Small Business', 'opportunity_preference': 'Entrepreneurship', 'expected_income': '₹10,000 - ₹18,000',
            'work_type': 'Local', 'profile_summary': 'Experienced in tailoring and entrepreneurship-focused local commerce.'
        },
        {
            'full_name': 'Data Analyst Aspirant', 'age': 21, 'education': 'B.Sc.', 'location': 'Tirunelveli',
            'preferred_work_location': 'Tirunelveli', 'skills': 'Python, SQL, Excel',
            'experience_level': 'Beginner', 'years_experience': 0.5, 'availability': 'Full-time',
            'interests': 'Data Analytics', 'opportunity_preference': 'Employment', 'expected_income': '₹10,000 - ₹15,000',
            'work_type': 'Remote', 'profile_summary': 'Building skills in data analysis and reporting.'
        },
        {
            'full_name': 'Skilled Technician', 'age': 28, 'education': 'ITI', 'location': 'Madurai',
            'preferred_work_location': 'Madurai', 'skills': 'Electrical Repair, Wiring, Maintenance, Troubleshooting',
            'experience_level': 'Skilled', 'years_experience': 4, 'availability': 'Full-time',
            'interests': 'Electrical Services, Maintenance', 'opportunity_preference': 'Employment', 'expected_income': '₹18,000 - ₹25,000',
            'work_type': 'Local', 'profile_summary': 'Ready for field technician and maintenance opportunities.'
        },
        {
            'full_name': 'Home Entrepreneur', 'age': 31, 'education': '12th', 'location': 'Tirunelveli',
            'preferred_work_location': 'Tirunelveli', 'skills': 'Tailoring, Embroidery, Customer Service, Marketing',
            'experience_level': 'Skilled', 'years_experience': 4, 'availability': 'Flexible',
            'interests': 'Textile, Small Business', 'opportunity_preference': 'Entrepreneurship', 'expected_income': '₹12,000 - ₹30,000',
            'work_type': 'Local', 'profile_summary': 'Wanting to grow a home-based tailoring and service business.'
        }
    ]


def seed_demo_data():
    conn = get_connection()
    try:
        has_users = conn.execute('SELECT COUNT(*) as total FROM users').fetchone()[0]
        has_opportunities = conn.execute('SELECT COUNT(*) as total FROM opportunities').fetchone()[0]

        if has_opportunities == 0:
            for opp in build_opportunities():
                conn.execute(
                    '''
                    INSERT INTO opportunities (
                        title, category, organization, description, location, remote_available,
                        required_skills, preferred_skills, minimum_experience, education_requirement,
                        availability, income_range, eligibility, benefits, application_deadline,
                        contact_info, work_type
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''',
                    (
                        opp['title'], opp['category'], opp['organization'], opp['description'], opp['location'],
                        1 if opp['remote_available'] else 0, opp['required_skills'], opp['preferred_skills'],
                        opp['minimum_experience'], opp['education_requirement'], opp['availability'], opp['income_range'],
                        opp['eligibility'], opp['benefits'], opp['application_deadline'], opp['contact_info'], opp['work_type']
                    )
                )

        if has_users == 0:
            for user in demo_users():
                cur = conn.execute(
                    '''
                    INSERT INTO users (
                        full_name, age, education, location, preferred_work_location, skills,
                        experience_level, years_experience, availability, interests,
                        opportunity_preference, expected_income, work_type, profile_summary
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''',
                    (
                        user['full_name'], user['age'], user['education'], user['location'], user['preferred_work_location'],
                        user['skills'], user['experience_level'], user['years_experience'], user['availability'], user['interests'],
                        user['opportunity_preference'], user['expected_income'], user['work_type'], user['profile_summary']
                    )
                )
                user_id = cur.lastrowid
                for skill in [s.strip() for s in user['skills'].split(',') if s.strip()]:
                    try:
                        conn.execute('INSERT INTO user_skills (user_id, skill) VALUES (?, ?)', (user_id, skill))
                    except Exception:
                        pass

        conn.execute(
            'INSERT OR IGNORE INTO notifications (user_id, message, is_read) VALUES (?, ?, 0)',
            (1, '3 new opportunities match your profile.')
        )
        conn.execute(
            'INSERT OR IGNORE INTO notifications (user_id, message, is_read) VALUES (?, ?, 0)',
            (2, 'Your Power BI skill gap appears in 4 recommended opportunities.')
        )
        conn.execute(
            'INSERT OR IGNORE INTO notifications (user_id, message, is_read) VALUES (?, ?, 0)',
            (3, 'A new local opportunity is available.')
        )

        conn.commit()
    finally:
        conn.close()


def get_demo_profile(slug):
    mapping = {
        'data-analyst-aspirant': 'Data Analyst Aspirant',
        'skilled-technician': 'Skilled Technician',
        'home-entrepreneur': 'Home Entrepreneur',
    }
    name = mapping.get(slug)
    if not name:
        return None
    conn = get_connection()
    try:
        row = conn.execute('SELECT * FROM users WHERE full_name = ?', (name,)).fetchone()
        if row:
            return dict(row)
        return None
    finally:
        conn.close()
