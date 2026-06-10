"""
Seed catalog of nonprofit organizations.
Based on real-world skills & causes, fabricated orgs with plausible metrics.
"""

# Each org: id, name, causes (list), skills_needed (list), description, impact, commitment, rating

catalog = [
    {
        "id": 1,
        "name": "Code for Community",
        "causes": ["education", "technology"],
        "skills_needed": ["coding", "design", "project management"],
        "description": "Builds open-source tools for under-resourced schools. Their learning management platform reaches 12,000 students across 30 districts.",
        "impact": "12,000 students reached, 30 school districts",
        "commitment": "weekly",
        "rating": 4.8
    },
    {
        "id": 2,
        "name": "Green Roots Alliance",
        "causes": ["environment", "housing"],
        "skills_needed": ["grant writing", "design", "data analysis"],
        "description": "Creates urban green spaces and community gardens in low-income neighborhoods. Last year they planted 1,400 trees and built 12 gardens.",
        "impact": "1,400 trees planted, 12 community gardens",
        "commitment": "monthly",
        "rating": 4.6
    },
    {
        "id": 3,
        "name": "Literacy League",
        "causes": ["education"],
        "skills_needed": ["teaching", "grant writing"],
        "description": "Tutoring and mentorship for K-12 students in underserved areas. 89% of participants improve reading scores by at least one grade level.",
        "impact": "89% improvement in reading scores, 2,400 students tutored",
        "commitment": "weekly",
        "rating": 4.9
    },
    {
        "id": 4,
        "name": "Habitat Helpers",
        "causes": ["housing", "environment"],
        "skills_needed": ["project management", "design", "data analysis"],
        "description": "Builds and repairs affordable housing with a focus on energy efficiency. Every home saves families an average of $800/year on utilities.",
        "impact": "180 homes built or renovated, $800/year savings per family",
        "commitment": "flexible",
        "rating": 4.7
    },
    {
        "id": 5,
        "name": "Health Bridge Collective",
        "causes": ["healthcare", "education"],
        "skills_needed": ["teaching", "design", "data analysis"],
        "description": "Provides free health literacy workshops and telehealth access in rural communities. Serves 6,000 patients annually.",
        "impact": "6,000 patients served, 200 workshops per year",
        "commitment": "monthly",
        "rating": 4.5
    },
    {
        "id": 6,
        "name": "Tech for Good Foundation",
        "causes": ["technology", "education"],
        "skills_needed": ["coding", "data analysis", "project management"],
        "description": "Develops data dashboards for food banks and homeless shelters to optimize resource distribution. Their tools help serve 50,000 meals monthly.",
        "impact": "50,000 meals served monthly via optimized logistics",
        "commitment": "flexible",
        "rating": 4.4
    },
    {
        "id": 7,
        "name": "Arts for All Initiative",
        "causes": ["education", "culture"],
        "skills_needed": ["design", "teaching", "grant writing"],
        "description": "Free after-school arts programs (music, theater, visual arts) for youth. 95% of participants say the program increased their confidence.",
        "impact": "2,800 youth served, 95% report increased confidence",
        "commitment": "weekly",
        "rating": 4.7
    },
    {
        "id": 8,
        "name": "Neighborhood Legal Aid",
        "causes": ["housing", "healthcare"],
        "skills_needed": ["grant writing", "data analysis", "project management"],
        "description": "Pro-bono legal clinics for tenants facing eviction and families navigating medical debt. 92% of clients avoid eviction.",
        "impact": "92% eviction-prevention rate, 1,200 families assisted",
        "commitment": "flexible",
        "rating": 4.6
    },
    {
        "id": 9,
        "name": "Climate Corps Youth",
        "causes": ["environment"],
        "skills_needed": ["teaching", "project management", "data analysis"],
        "description": "Engages high schoolers in local climate resilience projects: tree planting, rain gardens, and community education. Powered by 400 teen volunteers.",
        "impact": "400 teen volunteers, 15 community resilience projects annually",
        "commitment": "monthly",
        "rating": 4.3
    },
    {
        "id": 10,
        "name": "Food Rescue Network",
        "causes": ["housing", "healthcare"],
        "skills_needed": ["coding", "data analysis", "project management"],
        "description": "Uses a mobile app to coordinate surplus food pickup from restaurants and grocery stores, delivering it to shelters. Diverts 1.2M lbs of food yearly.",
        "impact": "1.2 million lbs of food diverted, 400 partner locations",
        "commitment": "flexible",
        "rating": 4.8
    }
]
