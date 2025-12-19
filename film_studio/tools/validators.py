"""
Regex validators from TP1 - Internal Tool
Validates email, phone, and IBAN formats using regex patterns
"""
import re


def validate_email(email: str) -> dict:
    """
    Validate email format using regex.
    
    Args:
        email: Email address to validate
        
    Returns:
        dict with 'valid' (bool) and 'message' (str)
    """
    # Standard email regex pattern
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    is_valid = bool(re.match(pattern, email))
    
    return {
        "valid": is_valid,
        "email": email,
        "message": "Valid email format" if is_valid else "Invalid email format"
    }


def validate_phone(phone: str) -> dict:
    """
    Validate phone number format using regex.
    Supports international formats: +33123456789, +1-234-567-8900, etc.
    
    Args:
        phone: Phone number to validate
        
    Returns:
        dict with 'valid' (bool) and 'message' (str)
    """
    # International phone pattern (supports + prefix and dashes/spaces)
    pattern = r'^\+?[1-9]\d{1,14}$|^\+?[1-9][\d\s\-\(\)]{7,}$'
    
    # Remove common separators for validation
    cleaned_phone = re.sub(r'[\s\-\(\)]', '', phone)
    is_valid = bool(re.match(pattern, cleaned_phone))
    
    return {
        "valid": is_valid,
        "phone": phone,
        "message": "Valid phone format" if is_valid else "Invalid phone format"
    }


def validate_iban(iban: str) -> dict:
    """
    Validate IBAN format using regex.
    Basic format check: 2 letters + 2 digits + up to 30 alphanumeric characters
    
    Args:
        iban: IBAN to validate
        
    Returns:
        dict with 'valid' (bool) and 'message' (str)
    """
    # IBAN pattern: 2 country letters + 2 check digits + account number
    pattern = r'^[A-Z]{2}[0-9]{2}[A-Z0-9]{1,30}$'
    
    # Remove spaces
    cleaned_iban = iban.replace(' ', '').upper()
    is_valid = bool(re.match(pattern, cleaned_iban))
    
    return {
        "valid": is_valid,
        "iban": iban,
        "message": "Valid IBAN format" if is_valid else "Invalid IBAN format"
    }


def validate_contract_info(email: str = None, phone: str = None, iban: str = None) -> dict:
    """
    Validate all contract information fields at once.
    
    Args:
        email: Optional email to validate
        phone: Optional phone to validate
        iban: Optional IBAN to validate
        
    Returns:
        dict with validation results for all provided fields
    """
    results = {
        "all_valid": True,
        "validations": {}
    }
    
    if email:
        email_result = validate_email(email)
        results["validations"]["email"] = email_result
        if not email_result["valid"]:
            results["all_valid"] = False
    
    if phone:
        phone_result = validate_phone(phone)
        results["validations"]["phone"] = phone_result
        if not phone_result["valid"]:
            results["all_valid"] = False
    
    if iban:
        iban_result = validate_iban(iban)
        results["validations"]["iban"] = iban_result
        if not iban_result["valid"]:
            results["all_valid"] = False
    
    return results
