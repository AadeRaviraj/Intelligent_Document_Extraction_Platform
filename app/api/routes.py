

#-----------------------------------------------------------------------------------------------------
#   Module Name   : routes.py
#   Description   : Defines API routes for the Intelligent Document Extraction Platform.
#                   Handles endpoints related to testing API health and uploading documents
#                   for further processing (OCR + extraction pipeline).
#
#   Author        : Raviraj Aade
#   Date          : 08/05/2026
#-----------------------------------------------------------------------------------------------------


from fastapi import APIRouter, UploadFile, File
import os
import shutil
from app.services.ocr_service import extract_text_from_image
from app.services.detector_service import detect_document_type
from app.services.extraction_service import extract_fields




router = APIRouter() # router object 


UPLOAD_FOLDER = "upload"

# make dir 
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


#-----------------------------------------------------------------------------------------------------
#   Function Name : testapi
#   Description   : Simple health check endpoint to verify that routes are working properly.
#   Endpoint      : GET /test
#   Parameters    : None
#   Returns       : JSON message confirming route functionality
#   Author        : Raviraj Aade
#   Date          : 08/05/2026
#-----------------------------------------------------------------------------------------------------

@router.get("/test")
def testapi():
    return{"message": "Routes Working successfully "}




#-----------------------------------------------------------------------------------------------------
#   Function Name : upload_document
#   Description   : Handles document upload from client.
#                   Saves uploaded file into local storage directory for further processing
#                   such as OCR extraction and document classification.
#
#   Endpoint      : POST /upload
#
#   Parameters    :
#       file (UploadFile) : Document file uploaded by user
#
#   Returns       :
#       JSON response containing filename and success message
#
#   Workflow      :
#       1. Receive file from request
#       2. Save file into upload directory
#       3. Return confirmation response
#
#   Author        : Raviraj Aade
#   Date          : 08/05/2026
#-----------------------------------------------------------------------------------------------------

@router.post("/upload")
async def upload_document(file : UploadFile = File(...)):
 
    file_path = os.path.join(UPLOAD_FOLDER,file.filename)  #
    
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
        
    text = extract_text_from_image(file_path)

    doc_type = detect_document_type(text)

    extracted_data = extract_fields(doc_type, text)
    
    return {
        "filename": file.filename,
        "document_type" : doc_type,
        "extracted_data" : extracted_data,
    }