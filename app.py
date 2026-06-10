"""
VolunteerMatch — Skills-based nonprofit recommendation engine.
Flask app with TF-IDF matching, feedback loop, and optional AI explanations.
"""

import os
import numpy as np
from flask import Flask, render_template, request, redirect, url_for, flash, session
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from seed_data import catalog
from ai_explain import ai_explain

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "change-me-for-production")

# ── In-memory feedback store (session-backed for simplicity) ──


def get_feedback():
    if "feedback" not in session:
        session["feedback"] = {}
    return session["feedback"]


# ── TF-IDF vectoriser built from catalog ──

def build_org_texts(orgs):
    """Concatenate causes + skills_needed + description for each org."""
    texts = []
    for o in orgs:
        tokens = o["causes"] + o["skills_needed"] + [o["description"]]
        texts.append(" ".join(tokens))
    return texts


org_texts = build_org_texts(catalog)
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(org_texts)


# ── Recommendation logic ──

def get_recommendations(selected_causes, selected_skills, availability, top_n=8):
    """Return list of dicts with rank, score, explanation, details."""
    # Build user query: filter causes + skills
    query_parts = selected_causes + selected_skills
    if not query_parts:
        return []
    query_text = " ".join(query_parts)

    # TF-IDF transform query
    query_vec = vectorizer.transform([query_text])
    sims = cosine_similarity(query_vec, tfidf_matrix).flatten()

    # Apply availability filter + feedback boosts
    feedback = get_feedback()
    scored = []
    for i, org in enumerate(catalog):
        # availability must match (or flexible matches any)
        if availability != "flexible" and org["commitment"] != availability:
            continue

        score = sims[i] * 100.0

        # Feedback adjustment: +15% for likes, -20% for dislikes
        org_fb = feedback.get(str(org["id"]), 0)
        if org_fb > 0:
            score *= 1.15
        elif org_fb < 0:
            score *= 0.80

        scored.append((score, org))

    # Sort descending by score
    scored.sort(key=lambda x: x[0], reverse=True)

    results = []
    for score, org in scored[:top_n]:
        # Build template explanation
        matched_causes = [c for c in org["causes"] if c in selected_causes]
        matched_skills = [s for s in org["skills_needed"] if s in selected_skills]

        # Try AI explanation; fall back to template
        ai_text = ai_explain(org, selected_causes, selected_skills)
        if ai_text:
            explanation = ai_text
        else:
            if matched_causes and matched_skills:
                explanation = (
                    f"You care about {matched_causes[0]} and bring {matched_skills[0]}. "
                    f"{org['name']} needs exactly that."
                )
            elif matched_causes:
                explanation = f"You're passionate about {matched_causes[0]}. {org['name']} works on that every day."
            elif matched_skills:
                explanation = f"Your {matched_skills[0]} skills are a great fit for {org['name']}."
            else:
                explanation = f"{org['name']} is looking for help and your profile shows potential."

        # Details for expandable section
        details = (
            f"<strong>Impact:</strong> {org['impact']}<br>"
            f"<strong>Rating:</strong> {'⭐' * int(round(org['rating']))} ({org['rating']}/5)<br>"
            f"<strong>Commitment needed:</strong> {org['commitment'].capitalize()}<br>"
            f"<strong>Skills they need:</strong> {', '.join(org['skills_needed'])}<br>"
            f"{org['description']}"
        )

        just_feedback = feedback.get(str(org["id"]), 0) != 0

        results.append({
            "id": org["id"],
            "name": org["name"],
            "score": round(score, 1),
            "explanation": explanation,
            "details": details,
            "just_feedback": just_feedback
        })

    return results


# ── Routes ──

@app.route("/", methods=["GET", "POST"])
def index():
    causes = sorted(set(c for org in catalog for c in org["causes"]))
    skills = sorted(set(s for org in catalog for s in org["skills_needed"]))

    selected_causes = []
    selected_skills = []
    selected_avail = "weekly"
    recommendations = []

    if request.method == "POST":
        selected_causes = request.form.getlist("causes")
        selected_skills = request.form.getlist("skills")
        selected_avail = request.form.get("availability", "weekly")

        if not selected_causes and not selected_skills:
            flash("Please select at least one cause or skill to get started.")
        else:
            recommendations = get_recommendations(
                selected_causes, selected_skills, selected_avail
            )
            if not recommendations:
                flash("No matches found for your criteria. Try selecting more causes or skills.")

    return render_template(
        "index.html",
        causes=causes,
        skills=skills,
        selected_causes=selected_causes,
        selected_skills=selected_skills,
        selected_avail=selected_avail,
        recommendations=recommendations
    )


@app.route("/feedback", methods=["POST"])
def feedback():
    org_id = request.form.get("org_id")
    fb_type = request.form.get("feedback")
    if org_id and fb_type in ("like", "dislike"):
        fb = get_feedback()
        if fb_type == "like":
            fb[org_id] = 1
        else:
            fb[org_id] = -1
        session["feedback"] = fb
        flash("Thanks for your feedback! Your future matches will adapt.")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
# recheck this
