import os
import re
import json
import joblib


# -----------------------------------
# Load ML Model
# -----------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "job_integrity_model.pkl"
)

ml_model = None

if os.path.exists(MODEL_PATH):
    try:
        ml_model = joblib.load(
            MODEL_PATH
        )
    except Exception:
        ml_model = None


# -----------------------------------
# Rule-Based Detection
# -----------------------------------

def rule_based_analysis(text):

    text_lower = text.lower()

    score = 0
    factors = []

    # 1. Unrealistic salary
    salary_patterns = [
        r"\b[5-9]\d{4}\b",
        r"\b[1-9]\d{5,}\b",
        r"\b\d+\s*(lakh|lakhs)\b",
        r"\b\d+\s*(crore|crores)\b"
    ]

    if any(
        re.search(pattern, text_lower)
        for pattern in salary_patterns
    ):
        score += 15
        factors.append(
            "Unusually high salary or income claim"
        )

    # 2. Payment request
    payment_words = [
        "registration fee",
        "processing fee",
        "security deposit",
        "training fee",
        "pay money",
        "pay now",
        "send money",
        "payment required",
        "deposit"
    ]

    if any(
        word in text_lower
        for word in payment_words
    ):
        score += 25
        factors.append(
            "Job requires upfront paym" \
            "ent"
        )

    # 3. Urgency
    urgency_words = [
        "urgent hiring",
        "limited seats",
        "act now",
        "immediately",
        "today only",
        "last chance",
        "hurry"
    ]

    if any(
        word in text_lower
        for word in urgency_words
    ):
        score += 10
        factors.append(
            "Creates unnecessary urgency"
        )

    # 4. Personal email
    email_pattern = r"\b[\w\.-]+@(gmail|yahoo|hotmail|outlook)\.(com|in|net)\b"

    if re.search(
        email_pattern,
        text_lower
    ):
        score += 10
        factors.append(
            "Uses a personal email domain"
        )

    # 5. Suspicious recruitment claims
    recruitment_words = [
        "guaranteed job",
        "100% job",
        "selected without interview",
        "no interview",
        "direct selection",
        "pre-selected",
        "job confirmed"
    ]

    if any(
        word in text_lower
        for word in recruitment_words
    ):
        score += 15
        factors.append(
            "Suspicious recruitment or selection claim"
        )

    # 6. Sensitive information
    sensitive_words = [
        "otp",
        "bank password",
        "bank credentials",
        "atm pin",
        "card pin",
        "password",
        "aadhaar"
    ]

    if any(
        word in text_lower
        for word in sensitive_words
    ):
        score += 20
        factors.append(
            "Requests sensitive personal information"
        )

    # 7. Shortened URLs
    shortened_domains = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd",
        "cutt.ly"
    ]

    if any(
        domain in text_lower
        for domain in shortened_domains
    ):
        score += 10
        factors.append(
            "Contains a shortened external link"
        )

    # 8. WhatsApp / Telegram
    messaging_words = [
        "whatsapp",
        "telegram"
    ]

    if any(
        word in text_lower
        for word in messaging_words
    ):
        score += 8
        factors.append(
            "Recruitment relies on messaging apps"
        )

    # 9. Crypto / investment
    crypto_words = [
        "bitcoin",
        "crypto",
        "cryptocurrency",
        "investment",
        "guaranteed returns",
        "daily returns"
    ]

    if any(
        word in text_lower
        for word in crypto_words
    ):
        score += 15
        factors.append(
            "Contains investment or cryptocurrency claims"
        )

    # 10. Too-good-to-be-true income
    income_words = [
        "earn unlimited income",
        "earn 1 lakh",
        "earn 100000",
        "earn 50000",
        "earn 30000 daily",
        "work two hours",
        "no experience required"
    ]

    if any(
        word in text_lower
        for word in income_words
    ):
        score += 15
        factors.append(
            "Contains unrealistic income claims"
        )

    # 11. Informal document/contact request
    informal_words = [
        "send your documents",
        "send documents on whatsapp",
        "contact on telegram",
        "send aadhaar"
    ]

    if any(
        word in text_lower
        for word in informal_words
    ):
        score += 10
        factors.append(
            "Requests documents through informal channels"
        )

    return score, factors


# -----------------------------------
# ML Prediction
# -----------------------------------

def ml_analysis(text):

    if ml_model is None:
        return 0, 0.0

    try:

        prediction = ml_model.predict(
            [text]
        )[0]

        probabilities = ml_model.predict_proba(
            [text]
        )[0]

        fake_probability = float(
            probabilities[1]
        )

        ml_score = round(
            fake_probability * 100
        )

        return (
            int(prediction),
            ml_score
        )

    except Exception:

        return 0, 0.0


# -----------------------------------
# Combined Detection Engine
# -----------------------------------

def analyze_job(text):

    if not text:
        return {
            "risk_score": 0,
            "risk_level": "Low Risk",
            "risk_factors": [],
            "ml_prediction": 0,
            "ml_score": 0
        }

    text = str(text).strip()

    # -----------------------------------
    # Rule Analysis
    # -----------------------------------

    rule_score, rule_factors = (
        rule_based_analysis(text)
    )

    # -----------------------------------
    # ML Analysis
    # -----------------------------------

    ml_prediction, ml_score = (
        ml_analysis(text)
    )

    # -----------------------------------
    # Combine Scores
    # -----------------------------------

    if ml_model is not None:

        # ML gets slightly higher importance
        combined_score = round(
            (rule_score * 0.40)
            +
            (ml_score * 0.60)
        )

    else:

        combined_score = rule_score

    # -----------------------------------
    # Strong ML Fake Detection
    # -----------------------------------

    if (
        ml_model is not None
        and ml_prediction == 1
        and ml_score >= 60
    ):

        rule_factors.append(
            "NLP model detected language patterns associated with fraudulent job postings"
        )

    # -----------------------------------
    # Strong Rule Detection
    # -----------------------------------

    if rule_score >= 60:

        rule_factors.append(
            "Multiple high-risk scam indicators were detected"
        )

    # -----------------------------------
    # Remove Duplicate Factors
    # -----------------------------------

    factors = list(
        dict.fromkeys(
            rule_factors
        )
    )

    # -----------------------------------
    # Keep Score Between 0 and 95
    # -----------------------------------

    combined_score = max(
        0,
        min(
            combined_score,
            95
        )
    )

    # -----------------------------------
    # Risk Level
    # -----------------------------------

    if combined_score >= 60:

        risk_level = "High Risk"

    elif combined_score >= 30:

        risk_level = "Medium Risk"

    else:

        risk_level = "Low Risk"

    return {
        "risk_score": combined_score,
        "risk_level": risk_level,
        "risk_factors": factors,
        "ml_prediction": ml_prediction,
        "ml_score": ml_score
    }
    # -----------------------------------
    # Combine Rule + ML Scores
    # -----------------------------------

    if ml_model is not None:

        combined_score = round(
            (rule_score * 0.55)
            +
            (ml_score * 0.45)
        )

    else:

        combined_score = rule_score

    # Add ML warning when appropriate
    if (
        ml_model is not None
        and ml_prediction == 1
        and ml_score >= 60
    ):
        rule_factors.append(
            "NLP model detected language patterns associated with fraudulent job postings"
        )

    # Remove duplicate factors
    factors = list(
        dict.fromkeys(
            rule_factors
        )
    )

    # Keep score within 0-95
    combined_score = max(
        0,
        min(
            combined_score,
            95
        )
    )

    # -----------------------------------
    # Risk Level
    # -----------------------------------

    if combined_score >= 60:

        risk_level = "High Risk"

    elif combined_score >= 30:

        risk_level = "Medium Risk"

    else:

        risk_level = "Low Risk"

    return {
        "risk_score": combined_score,
        "risk_level": risk_level,
        "risk_factors": factors,

        # ML information
        "ml_prediction": ml_prediction,
        "ml_score": ml_score
    }