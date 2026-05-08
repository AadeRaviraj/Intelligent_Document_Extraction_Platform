from pydantic import BaseModel
from typing import Dict





# -----------------------------------------------------------------------------
# Class Name    : DocumentResponse
# Description   : Defines the standard response format for extracted documents.
#                  This schema is used to maintain consistency in API outputs.
#
# Fields        :
#     document_type  (str)  : Type of the document (aadhaar, passport, etc.)
#     extracted_data (Dict)  : Key-value pairs of extracted fields from document
#
# Usage         :
#     Used in FastAPI response models to ensure structured JSON output
#
# Example Output:
#     {
#         "document_type": "aadhaar",
#         "extracted_data": {
#             "aadhaar_number": "1234 5678 9012"
#         }
#     }
#
# Author        : Raviraj Aade
# Date          : 08/05/2026
# -----------------------------------------------------------------------------
class DocumentResponse(BaseModel):

    document_type: str

    extracted_data: Dict