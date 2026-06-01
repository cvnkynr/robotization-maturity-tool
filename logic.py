"""
Core calculation logic for robotization maturity assessment.
"""

from questions import KEY_FACTORS, MATURITY_LEVELS, RECOMMENDATIONS


def calculate_kf_scores(answers: dict) -> dict:
    """
    Calculate per-KF average score from raw answers dict.
    answers = {"KF1_Q1": 3, "KF1_Q2": 4, ...}
    Returns {"KF1": 3.5, "KF2": 2.0, ...}
    """
    kf_scores = {}
    for kf_id, kf_data in KEY_FACTORS.items():
        q_ids = [q["id"] for q in kf_data["questions"]]
        scores = [answers[q_id] for q_id in q_ids if q_id in answers]
        kf_scores[kf_id] = round(sum(scores) / len(scores), 2) if scores else 0.0
    return kf_scores


def calculate_overall_score(kf_scores: dict) -> float:
    """Return the unweighted average across all KF scores."""
    values = list(kf_scores.values())
    return round(sum(values) / len(values), 2) if values else 0.0


def determine_maturity_level(overall_score: float) -> int:
    """Map a numeric score to a maturity level integer (1–5)."""
    for level, data in MATURITY_LEVELS.items():
        lo, hi = data["range"]
        if lo <= overall_score <= hi:
            return level
    # Clamp edge cases
    if overall_score < 1.0:
        return 1
    return 5


def get_maturity_info(level: int) -> dict:
    return MATURITY_LEVELS[level]


def get_recommendations(level: int) -> dict:
    return RECOMMENDATIONS[level]


def get_radar_data(kf_scores: dict) -> tuple:
    """Return (labels, values) suitable for a radar/spider chart."""
    labels = []
    values = []
    for kf_id, kf_data in KEY_FACTORS.items():
        labels.append(f"{kf_id}\n{kf_data['name']}")
        values.append(kf_scores.get(kf_id, 0.0))
    return labels, values


def score_to_label(score: float) -> str:
    level = determine_maturity_level(score)
    return MATURITY_LEVELS[level]["label"]


def build_summary(company_info: dict, answers: dict) -> dict:
    """Build a complete result summary dict for display and PDF export."""
    kf_scores = calculate_kf_scores(answers)
    overall = calculate_overall_score(kf_scores)
    level = determine_maturity_level(overall)

    return {
        "company_info": company_info,
        "kf_scores": kf_scores,
        "overall_score": overall,
        "maturity_level": level,
        "maturity_info": get_maturity_info(level),
        "recommendations": get_recommendations(level),
        "answers": answers,
    }
