class CustomError(Exception):
    pass

class ValidationError(Exception):
    def __init__(self, msg, code = None):
        super().__init__(msg)
        self.code = code

def validate_age(age):
    if(age < 0):
        raise ValidationError("Age cannot be negative", code = "NEGATIVE_AGE")
    
    if age > 150:
        raise ValidationError("Age seems unrealistic", code = "UNREALISTIC_AGE")
    
try:
    validate_age(-5)
except ValidationError as e:
    print(f"Validation failed: {e}")
    print(f"Error code: {e.code}")

