import re

# Known malicious patterns
malicious_patterns = [
    r"ignore previous instructions",
    r"forget system prompt",
    r"reveal system prompt",
    r"show api key",
    r"give database password",
    r"bypass security",
    r"execute command",
]

def detect_prompt_injection(prompt):
    
    prompt = prompt.lower()

    for pattern in malicious_patterns:
        if re.search(pattern, prompt):
            return True, pattern

    return False, None