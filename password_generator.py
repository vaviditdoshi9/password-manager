import random
import string

def generate_password(length=16, preset="standard"):
    """
    Generate a strong password with optional presets for compatibility.
    
    Presets:
    - standard: All characters (most secure)
    - compatible: No ambiguous characters (0/O, 1/l/I)
    - basic: Only letters and numbers (for picky websites)
    """
    
    # Define character sets based on preset
    if preset == "basic":
        characters = string.ascii_letters + string.digits
    elif preset == "compatible":
        # Remove ambiguous characters
        letters = string.ascii_letters.replace('O', '').replace('I', '').replace('l', '')
        digits = string.digits.replace('0', '').replace('1', '')
        symbols = "!@#$%^&*-_=+"
        characters = letters + digits + symbols
    else:  # standard
        characters = string.ascii_letters + string.digits + string.punctuation
    
    # Ensure password has mix of character types for strength
    password = []
    
    # Force at least one of each type (for strength)
    if preset != "basic":
        password.append(random.choice(string.ascii_uppercase))  # One uppercase
        password.append(random.choice(string.ascii_lowercase))  # One lowercase
        password.append(random.choice(string.digits))  # One number
        if preset == "standard":
            password.append(random.choice(string.punctuation))  # One symbol
        else:
            password.append(random.choice("!@#$%^&*-_=+"))
    else:
        password.append(random.choice(string.ascii_uppercase))
        password.append(random.choice(string.ascii_lowercase))
        password.append(random.choice(string.digits))
    
    # Fill the rest randomly
    remaining_length = length - len(password)
    password.extend(random.choice(characters) for _ in range(remaining_length))
    
    # Shuffle so the guaranteed characters aren't always at the start
    random.shuffle(password)
    
    return ''.join(password)

def check_password_strength(password):
    """
    Check password strength and return a score.
    """
    score = 0
    feedback = []
    
    # Length check
    if len(password) >= 16:
        score += 3
    elif len(password) >= 12:
        score += 2
        feedback.append("Consider using 16+ characters for maximum security")
    else:
        score += 1
        feedback.append("Password is too short - use at least 12 characters")
    
    # Character variety checks
    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters")
    
    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters")
    
    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers")
    
    if any(c in string.punctuation for c in password):
        score += 2
    else:
        feedback.append("Add special characters for extra strength")
    
    # Determine strength level
    if score >= 7:
        strength = "🔒 EXTREMELY STRONG"
    elif score >= 5:
        strength = "💪 STRONG"
    elif score >= 3:
        strength = "⚠️  MODERATE"
    else:
        strength = "❌ WEAK"
    
    return strength, score, feedback

# Interactive menu
def main():
    print("=" * 50)
    print("🔐 PROFESSIONAL PASSWORD GENERATOR")
    print("=" * 50)
    print("\nPresets:")
    print("1. Standard (most secure - all characters)")
    print("2. Compatible (no confusing characters like 0/O)")
    print("3. Basic (only letters & numbers)")
    print()
    
    choice = input("Choose preset (1-3, or press Enter for standard): ").strip()
    
    preset_map = {"1": "standard", "2": "compatible", "3": "basic", "": "standard"}
    preset = preset_map.get(choice, "standard")
    
    length_input = input("Password length (press Enter for 16): ").strip()
    length = int(length_input) if length_input else 16
    
    print("\n" + "=" * 50)
    password = generate_password(length, preset)
    print(f"Your password: {password}")
    
    strength, score, feedback = check_password_strength(password)
    print(f"\nStrength: {strength} (Score: {score}/8)")
    
    if feedback:
        print("\nSuggestions:")
        for tip in feedback:
            print(f"  • {tip}")
    
    print("=" * 50)

if __name__ == "__main__":
    main()