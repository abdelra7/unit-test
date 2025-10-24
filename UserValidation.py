import re

class UserValidation:
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validates if the provided email is in a proper format."""
        if email is None or email == "":
            return False
        
        # Email pattern: local@domain.tld
        # Allows letters, numbers, dots, underscores, hyphens in local part
        # Requires @ symbol, domain name, and valid TLD (2+ characters)
        pattern = r'^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        # Check for spaces
        if ' ' in email:
            return False
        
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_username(username: str) -> bool:
        """Validates username (3–20 chars, letters/numbers/underscore only)."""
        if username is None or username == "":
            return False
        
        # Username: 3-20 characters, only letters, numbers, and underscores
        pattern = r'^[a-zA-Z0-9_]{3,20}$'
        return bool(re.match(pattern, username))
    
    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        """Validates Egyptian phone number (starts with 010, 011, 012, 015 or 20 10, 20 11, 20 12, 20 15 — 11 digits total or 12 if it starts with 2)."""
        if phone is None or phone == "":
            return False
        
        # Check if contains only digits
        if not phone.isdigit():
            return False
        
        # Pattern 1: 11 digits starting with 010, 011, 012, or 015
        pattern1 = r'^(010|011|012|015)\d{8}$'
        
        # Pattern 2: 12 digits starting with 2010, 2011, 2012, or 2015
        pattern2 = r'^(2010|2011|2012|2015)\d{8}$'
        
        return bool(re.match(pattern1, phone) or re.match(pattern2, phone))
    
    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        """Validates Egyptian national ID (14 digits with valid date and governorate code)."""
        if national_id is None or national_id == "":
            return False
        
        # Must be exactly 14 digits
        if not national_id.isdigit() or len(national_id) != 14:
            return False
        
        # Extract components
        century = int(national_id[0])
        year = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])
        governorate = int(national_id[7:9])
        
        # Validate century code (2 for 1900s, 3 for 2000s)
        if century not in [2, 3]:
            return False
        
        # Validate month (01-12)
        if month < 1 or month > 12:
            return False
        
        # Validate day (01-31)
        if day < 1 or day > 31:
            return False
        
        # Validate governorate code (01-88)
        if governorate < 1 or governorate > 88:
            return False
        
        return True