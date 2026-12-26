
import string


DEFAULT_POLICY = {
    "minimum_length": 12,
    "require_uppercase": True,
    "require_lowercase": True,
    "require_number": True,
    "require_special": True
}


def evaluate_policy(password, policy=None):
    if not isinstance(password, str):
        raise TypeError("Password must be a string.")

    if policy is None:
        policy = DEFAULT_POLICY

    results = {
        "minimum_length": len(password) >= policy["minimum_length"],
        "uppercase": not policy["require_uppercase"]
        or any(char.isupper() for char in password),

        "lowercase": not policy["require_lowercase"]
        or any(char.islower() for char in password),

        "number": not policy["require_number"]
        or any(char.isdigit() for char in password),

        "special_character": not policy["require_special"]
        or any(char in string.punctuation for char in password)
    }

    passed = all(results.values())

    return {
        "passed": passed,
        "requirements": results
    }


if __name__ == "__main__":
    password = input("Enter a test password: ")

    report = evaluate_policy(password)

    print("\nPassword Policy Evaluation")
    print("--------------------------")
    print(f"Policy passed: {report['passed']}")

    for requirement, passed in report["requirements"].items():
        print(f"{requirement}: {'Passed' if passed else 'Failed'}")
