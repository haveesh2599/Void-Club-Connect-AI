WEIGHTS = {"interests": .40, "skills": .25, "careerGoals": .20, "activities": .10, "availability": .05}

def values(x):
    if isinstance(x, list):
        return {str(v).strip().lower() for v in x if str(v).strip()}
    return {str(x).strip().lower()} if x else set()

def match_score(student, club):
    a, b = values(student), values(club)
    if not a or not b:
        return 0.0
    return min(sum(any(x == y or x in y or y in x for y in b) for x in a) / len(a), 1.0)

def recommend_clubs(profile, clubs, limit=6):
    results = []
    for club in clubs:
        factors = {
            "interests": match_score(profile.get("interests"), club.get("interests")),
            "skills": match_score(profile.get("skills"), club.get("skills")),
            "careerGoals": match_score(profile.get("careerGoals"), club.get("careerGoals")),
            "activities": match_score(profile.get("activities"), club.get("activities")),
            "availability": 1.0 if profile.get("availability") and profile.get("availability") in club.get("availability", []) else .5
        }
        score = round(sum(factors[k] * WEIGHTS[k] for k in WEIGHTS) * 100)
        reason_labels = {"interests":"your interests","skills":"your skills","careerGoals":"your career goals","activities":"your preferred activities"}
        reasons = [f"Matches {reason_labels[k]}" for k in ("interests","skills","careerGoals","activities") if factors[k] >= .5]
        if not reasons: reasons = ["A community worth exploring beyond your current profile"]
        results.append({"club":club,"score":score,"reasons":reasons[:3],"breakdown":{k:round(v*100) for k,v in factors.items()}})
    return sorted(results,key=lambda x:x["score"],reverse=True)[:limit]
