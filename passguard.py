import getpass
import math
import re

def check_length(pw):
    if len(pw) >= 12:
        return 2
    elif len(pw) >= 8:
        return 1
    else:
        return 0
 
def check_lowercase(pw):
    return 1 if any(c.islower() for c in pw) else 0

def check_uppercase(pw):
    return 1 if any(c.isupper() for c in pw) else 0

def check_digits(pw):
    return 1 if any(c.isdigit() for c in pw) else 0

def check_symbols(pw):
    return 1 if any(not c.isalnum() and not c.isspace() for c in pw) else 0
 

def calculate_entropy(pw):
    pool_size = 0

    if check_lowercase(pw):
        pool_size += 26

    if check_uppercase(pw):
        pool_size += 26

    if check_digits(pw):
        pool_size += 10

    if check_symbols(pw):
        pool_size += 32

    if pool_size == 0:
        return 0.0

    entropy = len(pw) * math.log2(pool_size)

    return round(entropy, 2)

def estimate_crack_time(entropy, guesses_per_second=1_000_000_000):
    if entropy <= 0:
        return "Almost instantly"

    seconds = (2 ** (entropy - 1)) / guesses_per_second

    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        return f"{seconds / 60:.2f} minutes"
    elif seconds < 86400:
        return f"{seconds / 3600:.2f} hours"
    elif seconds < 31536000:
        return f"{seconds / 86400:.2f} days"
    elif seconds < 31536000 * 1000:
        return f"{seconds / 31536000:.2f} years"
    else:
        return "An extremely long time"

def check_common_password(pw):
    try:
        with open("common.txt", "r") as file:
            common_passwords = [
                word.strip().lower()
                for word in file
            ]

        pw = pw.lower()

        return any(word in pw for word in common_passwords if word)

    except FileNotFoundError:
        print("Warning: common.txt file not found.")
        return False

def detect_keyboard_sequence(pw):
    sequences = [
        "qwerty",
        "asdf",
        "zxcv",
        "1234",
        "2345",
        "abcd",
        "bcde"
    ]

    pw = pw.lower()

    for sequence in sequences:
        if sequence in pw:
            return True

    return False

def detect_repeated_characters(pw):
    for i in range(len(pw) - 2):
        if pw[i] == pw[i + 1] == pw[i + 2]:
            return True

    return False

def detect_year_pattern(pw):
    years = re.findall(r"19\d{2}|20\d{2}", pw)

    return len(years) > 0
  

def calculate_score(pw):
    score = 0

    # Basic checks
    score += check_length(pw)
    score += check_lowercase(pw)
    score += check_uppercase(pw)
    score += check_digits(pw)
    score += check_symbols(pw)

    # Pattern penalties
    if check_common_password(pw):
        score -= 3

    if detect_keyboard_sequence(pw):
        score -= 2

    if detect_repeated_characters(pw):
        score -= 1

    if detect_year_pattern(pw):
        score -= 1

    return max(0, score)


def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"
    

def generate_tips(pw):
    tips = []

    if len(pw) < 8:
        tips.append("Use at least 8 characters.")

    if len(pw) < 12:
        tips.append("Consider using 12 or more characters.")

    if not check_lowercase(pw):
        tips.append("Add at least one lowercase letter.")

    if not check_uppercase(pw):
        tips.append("Add at least one uppercase letter.")

    if not check_digits(pw):
        tips.append("Add at least one number.")

    if not check_symbols(pw):
        tips.append("Add at least one special symbol.")

    if check_common_password(pw):
        tips.append("Avoid common passwords and dictionary words.")

    if detect_keyboard_sequence(pw):
        tips.append("Avoid predictable keyboard sequences.")

    if detect_repeated_characters(pw):
        tips.append("Avoid repeated characters.")

    if detect_year_pattern(pw):
        tips.append("Avoid using years in your password.")

    return tips


    
def main():
    print("\n" + "=" * 40)
    print("          PASSGUARD")
    print("    Password Strength Checker")
    print("=" * 35)
    
    try:
        password = getpass.getpass("\nEnter your password: ")
        
        if not password:
            print("\nPlease enter a valid password.")
            return
    

        score = calculate_score(password)
        strength = get_strength(score)
        entropy = calculate_entropy(password)
        
        print("\nPassword Analysis Complete!")
        print("-" * 35)
        print(f"Score: {score}/6")
        print(f"Strength: {strength}")
        print(f"Entropy: {entropy} bits")
        crack_time = estimate_crack_time(entropy)
        print(f"Estimated Guessing Time: {crack_time}")
        tips = generate_tips(password)

        if tips:
            print("\nSuggestions:")
            for tip in tips:
                print("- " + tip)
        else:
            print("\nAll basic checks passed!")

        print("\nYour password was not displayed.")

    except KeyboardInterrupt:
        print("\n\nProgram stopped by user.")


if __name__ == "__main__":
    main()
