import re


def get_ai_response(message):

    text = message.lower().strip()

    if not text:
        return "Please enter a question so I can help you."


    # =========================================================
    # GREETINGS
    # =========================================================

    if any(
        word in text
        for word in [
            "hello",
            "hi",
            "hey",
            "hai",
            "good morning",
            "good afternoon",
            "good evening"
        ]
    ):
        return (
            "Hello! I'm the Job Integrity AI Assistant. "
            "I can help you understand fake jobs, scam warning signs, "
            "recruiters, salaries, risk scores and safe job searching."
        )


    # =========================================================
    # FAKE JOBS
    # =========================================================

    if (
        "fake job" in text
        or "fake jobs" in text
        or "job scam" in text
        or "job fraud" in text
        or "scam job" in text
        or text == "scam"
        or "fraud" in text
    ):
        return (
            "A potentially fake job may show warning signs such as "
            "upfront payment requests, unrealistic salaries, urgent hiring, "
            "unverified recruiters, suspicious links, requests for sensitive "
            "information, or unclear company details. Verify the employer "
            "independently before sharing money or personal information."
        )


    # =========================================================
    # IDENTIFY JOB SCAM
    # =========================================================

    if (
        "identify a job scam" in text
        or "identify job scam" in text
        or "detect a job scam" in text
        or "find a fake job" in text
        or "spot a fake job" in text
        or "how can i identify" in text
    ):
        return (
            "To identify a suspicious job, check for unrealistic salary claims, "
            "upfront fees, urgent pressure, personal email addresses, suspicious "
            "links, requests for OTPs or banking information, and recruiters "
            "who cannot be independently verified."
        )


    # =========================================================
    # REGISTRATION / PAYMENT FEES
    # =========================================================

    if (
        "registration fee" in text
        or "processing fee" in text
        or "training fee" in text
        or "security deposit" in text
        or "joining fee" in text
        or "application fee" in text
        or "pay money" in text
        or "pay fee" in text
        or "payment" in text
    ):
        return (
            "Be very cautious when a recruiter asks for money before employment. "
            "Registration fees, processing fees, security deposits and similar "
            "payments can be warning signs. Verify the company and the reason "
            "for the payment independently before paying."
        )


    # =========================================================
    # RISK SCORE
    # =========================================================

    if (
        "risk score" in text
        or "risk level" in text
        or "risk percentage" in text
        or "risk mean" in text
        or "score mean" in text
    ):
        return (
            "The Job Integrity risk score represents the number and strength "
            "of suspicious signals detected in a job advertisement. A higher "
            "score means more warning signals were detected. It is an automated "
            "screening indicator and should not be treated as absolute proof of fraud."
        )


    # =========================================================
    # RECRUITER VERIFICATION
    # =========================================================

    if (
        "verify recruiter" in text
        or "recruiter verification" in text
        or "check recruiter" in text
        or "recruiter real" in text
        or "recruiter genuine" in text
    ):
        return (
            "To verify a recruiter, check whether their email uses the company's "
            "official domain, search for their role on the company's official "
            "website, verify the job on the official careers page, and avoid "
            "sharing sensitive information until their identity is confirmed."
        )


    # =========================================================
    # COMPANY VERIFICATION
    # =========================================================

    if (
        "verify company" in text
        or "verify a company" in text
        or "company real" in text
        or "real company" in text
        or "company genuine" in text
        or "check company" in text
    ):
        return (
            "To verify a company, visit its official website, check its official "
            "careers page, compare the advertised position with the company's "
            "published vacancies, and use independently found contact information "
            "rather than relying only on contact details provided by the recruiter."
        )


    # =========================================================
    # SALARY
    # =========================================================

    if (
        "salary" in text
        or "salary offer" in text
        or "high salary" in text
        or "package" in text
        or "lpa" in text
    ):
        return (
            "A high salary is not automatically a sign of fraud. However, an "
            "unusually high salary compared with the required experience can "
            "be a warning sign, especially when combined with upfront payments, "
            "urgent hiring or unclear company information."
        )


    # =========================================================
    # GMAIL / PERSONAL EMAIL
    # =========================================================

    if (
        "gmail" in text
        or "yahoo" in text
        or "hotmail" in text
        or "personal email" in text
        or "personal mail" in text
    ):
        return (
            "A Gmail or other personal email address does not automatically mean "
            "a job is fake. However, for recruitment by an established company, "
            "compare the recruiter's details with the official company website "
            "and verify whether the job actually exists."
        )


    # =========================================================
    # WORK FROM HOME / REMOTE
    # =========================================================

    if (
        "work from home" in text
        or "work-from-home" in text
        or "wfh" in text
        or "remote job" in text
        or "remote work" in text
    ):
        return (
            "Work-from-home and remote jobs can be legitimate. Verify the employer, "
            "job responsibilities, salary terms and recruiter identity. Be careful "
            "with remote offers promising extremely high earnings for very little "
            "work or asking for upfront payments."
        )


    # =========================================================
    # PART-TIME JOBS
    # =========================================================

    if (
        "part time" in text
        or "part-time" in text
        or "parttime" in text
    ):
        return (
            "Part-time jobs can be genuine. Check the employer, actual duties, "
            "working hours, payment terms and recruitment process. Be especially "
            "careful if the job promises very high earnings for very little work."
        )


    # =========================================================
    # NO EXPERIENCE
    # =========================================================

    if (
        "no experience" in text
        or "without experience" in text
        or "freshers" in text
        or "fresher" in text
    ):
        return (
            "Jobs for freshers or candidates without experience can be legitimate. "
            "However, be cautious when the offer combines no experience requirements "
            "with extremely high earnings, immediate selection or payment requests."
        )


    # =========================================================
    # SENSITIVE INFORMATION
    # =========================================================

    if (
        "otp" in text
        or "aadhaar" in text
        or "aadhar" in text
        or "pan card" in text
        or "bank account" in text
        or "bank details" in text
        or "credit card" in text
        or "debit card" in text
        or "password" in text
        or "pin" in text
    ):
        return (
            "Never casually share passwords, OTPs, PINs or banking credentials "
            "with an unverified recruiter. Identity documents should also only be "
            "provided when there is a legitimate and verified reason."
        )


    # =========================================================
    # PHISHING
    # =========================================================

    if (
        "phishing" in text
        or "phishing attack" in text
        or "fake link" in text
        or "suspicious link" in text
    ):
        return (
            "Phishing is an attempt to trick you into revealing information or "
            "opening a malicious link. In recruitment, be cautious with shortened "
            "URLs, unexpected login pages, requests for OTPs and links that do not "
            "match the official company's domain."
        )


    # =========================================================
    # WHATSAPP / TELEGRAM
    # =========================================================

    if (
        "whatsapp" in text
        or "telegram" in text
        or "messaging app" in text
    ):
        return (
            "Recruitment through WhatsApp or Telegram is not automatically fraudulent. "
            "However, verify the recruiter and company independently. Be cautious if "
            "the conversation asks for money, sensitive information or suspicious links."
        )


    # =========================================================
    # HOW JOB INTEGRITY WORKS
    # =========================================================

    if (
        "how does job integrity work" in text
        or "how job integrity works" in text
        or "how does job integrity detect" in text
        or "how does this system work" in text
        or "how do you detect fake jobs" in text
    ):
        return (
            "Job Integrity analyzes job advertisements using machine-learning and "
            "rule-based detection. It looks for signals such as suspicious salary "
            "claims, payment requests, urgency, sensitive-information requests, "
            "personal email addresses and other scam-related language patterns."
        )


    # =========================================================
    # SCANNER
    # =========================================================

    if (
        "check this job" in text
        or "check job" in text
        or "analyze job" in text
        or "analyse job" in text
        or "scan job" in text
        or "scan this job" in text
    ):
        return (
            "Paste the job title, company name and complete job description into "
            "the Job Integrity scanner. You can also provide a job URL. The scanner "
            "analyzes the available information and produces a risk score and warning factors."
        )


    # =========================================================
    # SAFE JOB SEARCH
    # =========================================================

    if (
        "safe job search" in text
        or "search jobs safely" in text
        or "how can i safely apply" in text
        or "apply safely" in text
        or "job safety" in text
        or "stay safe" in text
    ):
        return (
            "For safer job searching, verify the employer independently, check "
            "the official careers page, verify recruiter details, avoid rushing "
            "because of pressure tactics, never send money to an unverified "
            "recruiter, and protect passwords, OTPs and banking information."
        )


    # =========================================================
    # SUSPICIOUS JOB OFFER
    # =========================================================

    if (
        "suspicious job offer" in text
        or "suspicious offer" in text
        or "received a suspicious" in text
        or "what should i do" in text
    ):
        return (
            "Stop before sending money or sensitive information. Save the job "
            "details, verify the company through its official website, check the "
            "recruiter's identity independently, and use the Job Integrity scanner "
            "to analyze the advertisement."
        )


    # =========================================================
    # GUARANTEED JOB
    # =========================================================

    if (
        "guaranteed job" in text
        or "100% job" in text
        or "guaranteed selection" in text
        or "direct selection" in text
        or "no interview" in text
    ):
        return (
            "Claims such as guaranteed employment, 100% selection or selection "
            "without a normal recruitment process can be warning signs. Verify "
            "the position through the employer's official recruitment channels."
        )


    # =========================================================
    # UNREALISTIC INCOME
    # =========================================================

    if (
        "unlimited income" in text
        or "earn lakhs" in text
        or "earn 1 lakh" in text
        or "earn 50000" in text
        or "earn 30000 daily" in text
        or "easy money" in text
        or "quick money" in text
    ):
        return (
            "Be cautious about job advertisements promising unusually high or "
            "unlimited income with very little work or experience. Compare the "
            "offer with realistic compensation for the role and verify the employer."
        )


    # =========================================================
    # URGENCY
    # =========================================================

    if (
        "urgent hiring" in text
        or "urgent job" in text
        or "act now" in text
        or "limited seats" in text
        or "hurry" in text
        or "immediately" in text
        or "today only" in text
    ):
        return (
            "Urgency can be used to pressure candidates into making quick decisions. "
            "Take time to verify the employer, recruiter, job description and payment "
            "requirements before proceeding."
        )


    # =========================================================
    # SAVED JOBS
    # =========================================================

    if (
        "saved jobs" in text
        or "save job" in text
        or "bookmark job" in text
    ):
        return (
            "You can save interesting jobs in Job Integrity so you can review them "
            "later without scanning the same advertisement again."
        )


    # =========================================================
    # REPORT SCAM
    # =========================================================

    if (
        "report scam" in text
        or "report a scam" in text
        or "report suspicious job" in text
    ):
        return (
            "If you believe a job advertisement is suspicious, use the Report Scam "
            "section in Job Integrity. Provide the job title, company information, "
            "job description and the reason you believe it is suspicious."
        )


    # =========================================================
    # DASHBOARD
    # =========================================================

    if (
        "dashboard" in text
        or "my reports" in text
        or "statistics" in text
        or "safety center" in text
    ):
        return (
            "The Job Integrity dashboard gives you access to job scanning, reports, "
            "saved jobs, statistics, scam reporting, the Safety Center and the AI Assistant."
        )


    # =========================================================
    # DEFAULT RESPONSE
    # =========================================================

    return (
        "I can help you with fake jobs, scam warning signs, recruiter verification, "
        "company verification, salaries, risk scores, suspicious links, payment "
        "requests and safe job searching. Try asking a question such as "
        "\"How can I verify a recruiter?\""
    )