
#-----------------------------------------------------------------------------------------------------
#   Module Name   : ocr_service.py
#   Description   : Provides OCR (Optical Character Recognition) functionality
#                   to extract raw text from image-based documents.
#                   Uses Tesseract OCR engine to convert image content into machine-readable text.
#
#   Author        : Raviraj Aade
#   Date          : 08/05/2026
#-----------------------------------------------------------------------------------------------------

import pytesseract
from PIL import Image
from loguru import logger

# -----------------------------------------------------------------------------
# Libraries Used:
#
# pytesseract : OCR engine wrapper used to extract text from images
# PIL (Pillow) : Used to open and process image files
# loguru       : Provides advanced logging for debugging and monitoring
# -----------------------------------------------------------------------------






#-----------------------------------------------------------------------------------------------------
#   Function Name : extract_text_from_image
#   Description   : Extracts textual content from an image using OCR.
#                   This function is a core part of the document processing pipeline.
#                   It reads an image file, applies Tesseract OCR, and returns extracted text.
#
#   Input         :
#       image_path (str) : Path of the image file to be processed
#
#   Output        :
#       text (str) : Extracted text from the image
#
#   Workflow      :
#       1. Load image from file system
#       2. Apply Tesseract OCR engine
#       3. Convert image content into text
#       4. Return extracted text
#
#   Error Handling:
#       Logs error using loguru if OCR processing fails
#       Returns empty string in case of failure
#

#   Author        : Raviraj Aade
#   Date          : 08/05/2026
#-----------------------------------------------------------------------------------------------------

def extract_text_from_image(image_path: str):

    try:
        logger.info("Starting OCR Extraction")

        image = Image.open(image_path)

        text = pytesseract.image_to_string(image)

        logger.info("OCR Extraction Completed")

        return text

    except Exception as e:
        logger.error(f"OCR Error: {str(e)}")
        return ""