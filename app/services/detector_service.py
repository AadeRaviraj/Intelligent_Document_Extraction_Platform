# -----------------------------------------------------------------------------
# Function Name : detect_document_type
# Description    : Identifies the type of document based on extracted OCR text.
#                  Uses keyword matching to classify documents into predefined
#                  categories such as Aadhaar, PAN, Passport, Driving Licence,
#                  and Invoice.
#
# Input         :
#     text (str) : Extracted OCR text from the document
#
# Output        :
#     str : Detected document type
#           Possible values:
#           - aadhaar
#           - pan
#           - passport
#           - driving_licence
#           - invoice
#           - unknown
#
# Logic         :
#     - Converts text to lowercase for case-insensitive matching
#     - Searches for specific keywords in the text
#     - Returns corresponding document type
#
# Approach      :
#     Rule-based keyword classification (simple NLP approach)
#
# Author        : Raviraj Aade
# Date          : 08/05/2026
# -----------------------------------------------------------------------------

def detect_document_type(text : str):
    
    text = text.lower() # make it lower 
    
    if "aadhaar" in text or "government of india" in text or "uidai" in  text:
        return "aadhaar"
     
    elif "income tax" in text:
        return "pan"

    elif "passport" in text:
        return "passport"

    elif "driving licence" in   text:
        return "driving_licence"

    elif "invoice" in text:
        return "invoice"

    else:
        return "unknown"