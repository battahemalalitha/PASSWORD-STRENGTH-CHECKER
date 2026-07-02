import string

def check_password_strength(password):
    
    length_criteria = len(password) >= 8
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(char in string.punctuation for char in password)
    
    
    conditions = [length_criteria, has_upper, has_lower, has_digit, has_special]
    score = sum(conditions)
    

    if score <= 2:
        strength = "Weak"
        feedback = "Tips to improve: Make it at least 8 characters long, add mixed case letters, numbers, and special symbols."
    elif score <= 4:
        strength = "Okay"
        feedback = "Tips to improve: Try adding more variety (e.g., numbers or special characters like @, #, $, etc.) if missing."
    else:
        strength = "Strong"
        feedback = "Great job! This is a robust and secure password."
        
    return strength, score, feedback, conditions

def main():
    print("=" * 50)
    print("      Welcome to the Password Strength Checker")
    print("=" * 50)
    
    while True:
        password = input("\nEnter a password to evaluate (or type 'exit' to quit): ")
        
        if password.lower() == 'exit':
            print("\nThank you for using the Password Strength Checker. Stay safe!")
            break
            
        if not password:
            print("Password cannot be empty. Please try again.")
            continue
            
        
        strength, score, feedback, criteria = check_password_strength(password)
        
        
        print(f"\n--- Analysis Results for: '{password}' ---")
        print(f"Password Strength:  [{strength.upper()}] (Score: {score}/5)")
        print(f"Feedback:          {feedback}")
        print("-" * 40)
        print(f"  [ {'✓' if criteria[0] else '✗'} ] At least 8 characters long (Length: {len(password)})")
        print(f"  [ {'✓' if criteria[1] else '✗'} ] Contains uppercase letters")
        print(f"  [ {'✓' if criteria[2] else '✗'} ] Contains lowercase letters")
        print(f"  [ {'✓' if criteria[3] else '✗'} ] Contains numeric digits")
        print(f"  [ {'✓' if criteria[4] else '✗'} ] Contains special characters (e.g., !, @, #)")
        print("=" * 50)

if __name__ == "__main__":
    main()