def calculate_financials(data):
    age = int(data['age'])
    salary = float(data['salary'])
    expenses = float(data['expenses'])
    savings = float(data['savings'])
    debt = float(data['debt'])

    monthly_savings = salary - expenses

    emergency_fund = expenses * 6

    score = 0

    if savings >= emergency_fund:
        score += 25
    if monthly_savings > 0.2 * salary:
        score += 25
    if debt < 0.3 * salary:
        score += 25
    if savings > 0:
        score += 25

    if score >= 75:
        status = "Excellent"
    elif score >= 50:
        status = "Good"
    else:
        status = "Needs Improvement"

    equity = 100 - age
    debt_alloc = age

    sip = monthly_savings * 0.3

    return {
        "monthly_savings": monthly_savings,
        "emergency_fund": emergency_fund,
        "money_health_score": score,
        "status": status,
        "sip_recommendation": sip,
        "asset_allocation": {
            "equity": equity,
            "debt": debt_alloc
        }
    }