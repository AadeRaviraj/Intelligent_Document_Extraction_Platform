# ==========================================================
# Project : Intelligent Document Extraction Platform
# Author  : Raviraj Aade
# Purpose : Upload, process, and extract structured data
#           from documents such as Aadhaar Card,
#           Driving Licence, Passport, and Invoices
#           using OCR and LLM integration.
#
# Features:
# - OCR-based text extraction
# - Template-based field mapping
# - Configurable output fields
# - Database storage
# - API-based architecture
# - Logging & exception handling
#
# Tech Stack:
# FastAPI, PostgreSQL, SQLAlchemy,
# Tesseract/PaddleOCR, Streamlit
#
# Date    : 08/05/2026
# ==========================================================


from fastapi import FastAPI
from app.api.routes import router




#-----------------------------------------------------------------------------------------------------
#   Function name :  main
#   Description :    Entry point of the Platform Surveillance System.
#                    Handles command-line arguments to control script behaviour :
#                      --h or --H                      -> Display help information
#                      --u or --U                      -> Display usage instructions
#                      <interval> <folder> <email>     -> Start scheduled surveillance
#                    Schedules send_mail() to run at the defined time interval,
#                    which internally generates a fresh log and emails it.
#                    Keeps the script running using an infinite loop.
#   Usage        :   python PlatformSurveillance.py 10 Demo receiver@gmail.com
#   Parameter :      None (reads from sys.argv)
#   Return :         None
#   Date :           14/02/2026
#   Author:          Raviraj Aade
#----------------------------------------------------------------------------------------------------

app = FastAPI(
      title="Intelligent Document Extraction Platform"
)


app.include_router(router)



#-----------------------------------------------------------------------------------------------------
#   Function Name :  home
#   Description   :  Root endpoint of the Intelligent Document Extraction Platform.
#                    Verifies whether the FastAPI server is running successfully.
#                    Returns a welcome message and API status response.
#
#   Endpoint      :  GET /
#
#   Parameters    :  None
#
#   Returns       :  JSON response containing API status message.
#
#   Author        :  Raviraj Aade
#   Date          :  08/05/2026
#-----------------------------------------------------------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "API Running Successfully"
    }