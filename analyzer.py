import math
import string
import secrets

def analyze_length_and_types(password):
    """Check length and which kinds of characters the password uses."""
    return {
        "length": len(password),
        "has_lower": any(c in string.ascii_lowercase for c in password),
        "has_upper": any(c in string.ascii_uppercase for c in password),
        "has_digit": any(c in string.digits for c in password),
        "has_symbol": any(c in string.punctuation for c in password),
    }


def calculate_entropy(password):
    """Estimate how unpredictable the password is, in bits.
    More bits = harder to guess."""
    pool = 0
    if any(c in string.ascii_lowercase for c in password):
        pool += 26
    if any(c in string.ascii_uppercase for c in password):
        pool += 26
    if any(c in string.digits for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += 32
    if pool == 0:
        return 0
    return round(len(password) * math.log2(pool), 1)
import os

# Load the common password list once, when the program starts
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
COMMON_FILE = os.path.join(BASE_DIR, "data", "common_passwords.txt")

try:
    with open(COMMON_FILE, encoding="utf-8") as f:
        COMMON_PASSWORDS = {line.strip().lower() for line in f if line.strip()}
except FileNotFoundError:
    COMMON_PASSWORDS = set()


def is_common_password(password):
    """True if the password is in the list of commonly used passwords."""
    return password.lower() in COMMON_PASSWORDS


KEYBOARD_ROWS = ["qwertyuiop", "asdfghjkl", "zxcvbnm", "1234567890"]


def find_patterns(password):
    """Look for weak patterns and return a list of plain-English warnings."""
    warnings = []
    lower = password.lower()

    # 1. Repeated characters like "aaaa"
    for i in range(len(lower) - 2):
        if lower[i] == lower[i + 1] == lower[i + 2]:
            warnings.append("Contains repeated characters (like 'aaa').")
            break

    # 2. Keyboard walks like "qwerty" or "asdf"
    found_walk = False
    for row in KEYBOARD_ROWS:
        for i in range(len(row) - 3):
            chunk = row[i:i + 4]
            if chunk in lower or chunk[::-1] in lower:
                warnings.append("Contains a keyboard pattern (like 'qwer' or '1234').")
                found_walk = True
                break
        if found_walk:
            break

    # 3. Years such as 1987 or 2024
    for i in range(len(lower) - 3):
        chunk = lower[i:i + 4]
        if chunk.isdigit() and 1900 <= int(chunk) <= 2100:
            warnings.append("Contains a year, which is easy to guess.")
            break

    # 4. Letter-for-symbol tricks like "P@ssw0rd"
    swaps = str.maketrans("@4310$5!7", "aaeiosslt")
    if lower.translate(swaps) in COMMON_PASSWORDS and lower not in COMMON_PASSWORDS:
        warnings.append("Looks like a common password with letters swapped for symbols.")

    return warnings
def format_time(seconds):
    """Turn a number of seconds into friendly text like '3 days'."""
    if seconds < 1:
        return "Instantly"
    units = [
        ("year", 365 * 24 * 3600),
        ("day", 24 * 3600),
        ("hour", 3600),
        ("minute", 60),
        ("second", 1),
    ]
    for name, size in units:
        if seconds >= size:
            value = seconds / size
            if name == "year" and value >= 1_000_000:
                return "Millions of years"
            if name == "year" and value >= 1000:
                return f"{int(value):,} years"
            value = int(value)
            return f"{value} {name}{'s' if value != 1 else ''}"
    return "Instantly"


def estimate_crack_time(entropy_bits):
    """Rough time for an attacker making 10 billion guesses per second."""
    guesses_per_second = 10_000_000_000
    seconds = (2 ** entropy_bits) / guesses_per_second / 2
    return format_time(seconds)


def analyze_password(password):
    """Run every check and return one result dictionary."""
    info = analyze_length_and_types(password)
    entropy = calculate_entropy(password)
    common = is_common_password(password)
    patterns = find_patterns(password)

    # Score: start from entropy (80 bits or more = full marks)
    score = min(100, entropy / 80 * 100)
    score -= 20 * len(patterns)          # each weak pattern costs 20 points
    if info["length"] < 8:
        score = min(score, 20)
    leet = any("swapped for symbols" in p for p in patterns)
    if common:
        score = min(score, 5)
    if leet:
        score = min(score, 10)
    score = max(0, round(score))

    if score < 30:
        label = "Weak"
    elif score < 55:
        label = "Fair"
    elif score < 80:
        label = "Strong"
    else:
        label = "Very Strong"

    # Crack time: patterns make guessing easier, so we reduce the entropy
    effective_entropy = max(0, entropy - 10 * len(patterns))
    crack_time = "Instantly" if (common or leet or not password) else estimate_crack_time(effective_entropy)
    checks = {
        "At least 8 characters": info["length"] >= 8,
        "At least 12 characters (recommended)": info["length"] >= 12,
        "Has lowercase letters": info["has_lower"],
        "Has uppercase letters": info["has_upper"],
        "Has numbers": info["has_digit"],
        "Has symbols": info["has_symbol"],
        "Not a commonly used password": not common,
    }

    tips = []
    if common:
        tips.append("This is a very commonly used password. Choose something unique.")
    if info["length"] < 12:
        tips.append("Make it longer. 12 or more characters is much safer.")
    if not info["has_upper"]:
        tips.append("Add uppercase letters.")
    if not info["has_lower"]:
        tips.append("Add lowercase letters.")
    if not info["has_digit"]:
        tips.append("Add some numbers.")
    if not info["has_symbol"]:
        tips.append("Add a symbol such as ! or #.")
    tips.extend(patterns)
    if not tips:
        tips.append("Great password! Use it for only one account.")

    return {
        "length": info["length"],
        "entropy": entropy,
        "score": score,
        "label": label,
        "is_common": common,
        "patterns": patterns,
        "crack_time": crack_time,
        "checks": checks,
        "tips": tips,
    }
def generate_passphrase(words=5):
    """Make a random passphrase like 'Blue-Tiger-Moon-Echo-Pear-42' using secure randomness."""
    word_file = os.path.join(BASE_DIR, "data", "wordlist.txt")
    with open(word_file, encoding="utf-8") as f:
        pool = sorted({line.strip().lower() for line in f if line.strip()})
    chosen = [secrets.choice(pool).capitalize() for _ in range(words)]
    number = secrets.randbelow(100)
    return "-".join(chosen) + "-" + str(number)
if __name__ == "__main__":
    tests = ["abc", "password", "P@ssw0rd", "Hello123", "qwerty2024", "aaa111", "T7#kLm9!qPz2"]
    for pw in tests:
        r = analyze_password(pw)
        print(f"{pw:15} score={r['score']:3}  {r['label']:12} crack time: {r['crack_time']}")