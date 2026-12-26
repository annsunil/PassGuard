import getpass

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
   
def calculate_score(pw):
    score = 0
    score += check_length(pw)
    score += check_lowercase(pw)
    score += check_uppercase(pw)
    score += check_digits(pw)
    score += check_symbols(pw)

    return score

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
       
        print("\nPassword Analysis Complete!")
        print("-" * 35)
        print(f"Score: {score}/6")
        print(f"Strength: {strength}")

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
