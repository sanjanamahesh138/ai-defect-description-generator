def build_prompt(defect_data, user_observation):

    return f"""
You are a Senior Manufacturing Quality Engineer.

Generate a professional and concise defect description.

Defect Information:

Defect Code:
{defect_data['defect_code']}

Product ID:
{defect_data['product_id']}

Location:
{defect_data['location']}

Defect Type:
{defect_data['defect_type']}

Severity:
{defect_data['severity']}

Historical Inspection Note:
{defect_data['inspection_note']}

Inspector Observation:
{user_observation}

Instructions:

Generate:
1. One professional defect summary.
2. Maximum 4 sentences.
3. Manufacturing quality language.
4. No bullet points.
5. Clear and concise.

Output only the defect description.
"""