from detector import detect_prompt_injection

def firewall_check(prompt):

    attack_detected, pattern = detect_prompt_injection(prompt)

    if attack_detected:
        return {
            "status": "blocked",
            "reason": f"Detected malicious pattern: {pattern}"
        }

    return {
        "status": "allowed",
        "reason": "Safe prompt"
    }