import re


# -----------------------------------------------------------------------------
# Function Name : extract_fields
# Description    : Extracts structured fields from OCR-extracted text based on
#                  detected document type. Uses regex-based templates for each
#                  supported document.
#
# Supported Documents:
#     - Aadhaar Card
#     - Passport
#
# Input         :
#     doc_type (str) : Type of document detected (aadhaar, passport, etc.)
#     text (str)     : OCR extracted raw text from document
#
# Output        :
#     dict : Extracted structured fields based on document type
#
# Logic         :
#     - Select extraction pattern based on document type
#     - Apply regex to find required fields
#     - Return extracted values in dictionary format
#
# Approach      :
#     Template-based + Regex extraction  
#
# Author        : Raviraj Aade
# Date          : 08/05/2026
# -----------------------------------------------------------------------------

def extract_fields(doc_type: str, text: str): 
    if doc_type == "aadhaar":

        # ---------------- AADHAAR NUMBER ----------------
        aadhaar_pattern = r"\d{4}\s\d{4}\s\d{4}"
        aadhaar_number = re.search(aadhaar_pattern, text)

        # ---------------- DOB ----------------
        dob_pattern = r"\d{2}/\d{2}/\d{4}"
        dob = re.search(dob_pattern, text)

        # ---------------- GENDER ----------------
        gender_pattern = r"MALE|FEMALE"
        gender = re.search(gender_pattern, text, re.IGNORECASE)

        # ---------------- NAME ----------------
        lines = text.split("\n")

        extracted_name = None

        for line in lines:

            line = line.strip()

            if not line:
                continue

            if aadhaar_number and aadhaar_number.group() in line:
                continue

            if line.isupper() or line.istitle():
                if len(line) > 5:
                    extracted_name = line
                    break

        return {
            "aadhaar_number": aadhaar_number.group() if aadhaar_number else None,
            "name": extracted_name,
            "dob": dob.group() if dob else None,
            "gender": gender.group() if gender else None
        }


    elif doc_type == "passport":
 
        passport_pattern = r"[A-Z][0-9]{7}"
        passport_number = re.search(passport_pattern, text)
 
        dob_pattern = r"\d{2}/\d{2}/\d{4}"
        dob = re.search(dob_pattern, text)
 
        lines = text.split("\n")

        extracted_name = None

        for line in lines:

            line = line.strip()

            if not line:
                continue

            if passport_number and passport_number.group() in line:
                continue

            if line.isupper() and len(line) > 5:
                extracted_name = line
                break

        return {
            "passport_number": passport_number.group() if passport_number else None,
            "name": extracted_name,
            "dob": dob.group() if dob else None
        }


    elif doc_type == "driving_licence":
 
        driving_licence_pattern = r"[A-Z]{2}\d{2}\s\d{11}"
        driving_licence_number = re.search(driving_licence_pattern, text)
 
        dob_pattern = r"\d{2}-\d{2}-\d{4}"
        dob = re.search(dob_pattern, text)
 
        name_pattern = r"Name:\s*([A-Z ]+)"
        name = re.search(name_pattern, text)

        return {
            "licence_number": driving_licence_number.group() if driving_licence_number else None,
            "name": name.group(1).strip() if name else None,
            "dob": dob.group() if dob else None
        }

    
    elif doc_type == "pan":  
        pan_pattern = r"[A-Z]{5}[0-9]{4}[A-Z]"
        pan_number = re.search(pan_pattern, text)
 
        dob_pattern = r"\d{2}/\d{2}/\d{4}"
        dob = re.search(dob_pattern, text)
 
        lines = text.split("\n\n")

        extracted_name = None

        for line in lines:

            line = line.strip()

            # ignore empty lines
            if not line:
                continue

            # skip lines containing PAN number
            if pan_number and pan_number.group() in line:
                continue

            # find uppercase name line
            if line.isupper() and len(line) > 5:
                extracted_name = line
                break

        return {
            "pan_number": pan_number.group() if pan_number else None,
            "name": extracted_name,
            "dob": dob.group() if dob else None
        }

    else:
        return {
            "message": "No extraction template available"
        }