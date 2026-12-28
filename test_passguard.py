
import passguard


def test_weak_password():
    assert passguard.get_strength(
        passguard.calculate_score("abc")
    ) == "Weak"


def test_medium_password():
    assert passguard.get_strength(
        passguard.calculate_score("Hello123")
    ) == "Medium"



def test_strong_password():
    assert passguard.get_strength(
        passguard.calculate_score("R8#mQ2!vLp9@")
    ) == "Strong"



def test_common_password():
    assert passguard.check_common_password("password") is True


def test_keyboard_sequence():
    assert passguard.detect_keyboard_sequence("Hello1234!") is True


def test_no_keyboard_sequence():
    assert passguard.detect_keyboard_sequence("HelloWorld") is False


def test_repeated_characters():
    assert passguard.detect_repeated_characters("Hellooo123!") is True


def test_year_pattern():
    assert passguard.detect_year_pattern("Password2024!") is True

def test_entropy_calculation():
    entropy = passguard.calculate_entropy("Password123!")
    assert isinstance(entropy, float)
    assert entropy > 0
    
def test_crack_time_estimate():
    result = passguard.estimate_crack_time(50)
    assert isinstance(result, str)
    assert len(result) > 0