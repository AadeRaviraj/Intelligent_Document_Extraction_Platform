# Intelligent Document Extraction Platform

A Rag-based intelligent document processing system that automatically extracts structured information from uploaded identity documents using OCR (Tesseract) and rule-based extraction (Regex + Keyword Detection).

---

## Project Objective

Eliminate manual data entry from identity documents by automating:

- Document image processing
- Text extraction using OCR
- Document type classification
- Structured field extraction
- JSON-based API response generation

---

## Core Idea

Documents like Aadhaar, PAN, Driving Licence, and Passport contain unstructured text in image format.
This system converts that unstructured image data into structured JSON using a step-by-step pipeline:

```
Image -> OCR -> Raw Text -> Document Detection -> Field Extraction -> JSON Output
```

---

## System Architecture

```
User (Streamlit UI)
        |
FastAPI Backend
        |
File Upload & Temporary Storage
        |
OCR Engine (Tesseract)
        |
Document Type Detection (Rule-Based Keywords)
        |
Regex-Based Field Extraction
        |
Structured JSON Response
```

---

## Tech Stack

| Layer            | Technology       | Purpose                            |
|------------------|------------------|------------------------------------|
| Backend API      | FastAPI          | REST API endpoints                 |
| Frontend UI      | Streamlit        | File upload & result display       |
| OCR Engine       | Tesseract OCR    | Image to Text conversion           |
| Image Processing | Pillow (PIL)     | Image preprocessing                |
| Field Parsing    | Regex (re)       | Extract structured fields          |
| Language         | Python 3.x       | Core development language          |

---

## Project Structure

```
document-extraction-platform/
|
|- app/
|   |- api/
|   |   |- routes/
|   |       |- documents.py        # Upload & extraction endpoints
|   |
|   |- services/
|   |   |- ocr_service.py          # Tesseract OCR logic
|   |   |- detection_service.py    # Document type detection
|   |   |- extraction_service.py   # Regex-based field extraction
|   |
|   |- utils/
|   |   |- logger.py               # Logging utility
|   |
|   |- main.py                     # FastAPI entry point
|
|- uploads/                        # Temporary uploaded files
|- streamlit_app.py                # Streamlit UI
|- requirements.txt                # Python dependencies
|- README.md
```

---

## Supported Document Types

| Document         | Fields Extracted                              |
|------------------|-----------------------------------------------|
| Aadhaar Card     | Name, DOB, Gender, Aadhaar Number, Address    |
| PAN Card         | PAN Number, Name, Date of Birth               |
| Driving Licence  | Name, Licence Number, DOB, Valid Till, Class  |
| Passport         | Name, Passport Number, Nationality, Expiry    |

---

## System Workflow

### Step 1 - Document Upload
User uploads a document image via Streamlit UI or directly via API.

### Step 2 - Temporary Storage
Uploaded file is saved temporarily in the uploads/ folder for processing.

### Step 3 - OCR Processing
Tesseract OCR reads the image and extracts raw text.

```
Input:  [Aadhaar Card Image]
Output: "Government of India Rahul Sharma Male DOB: 15/03/1995 9876 5432 1098"
```

### Step 4 - Document Type Detection
System identifies document type using keyword-based rules:

| Keyword Found                     | Document Type   |
|-----------------------------------|-----------------|
| "government of india", "aadhaar"  | Aadhaar Card    |
| "income tax department"           | PAN Card        |
| "driving licence"                 | Driving Licence |
| "passport"                        | Passport        |

### Step 5 - Field Extraction
Each document type uses regex patterns to extract specific fields:

```python
# Example: PAN Number extraction
r'[A-Z]{5}[0-9]{4}[A-Z]{1}'   ->   "EAVPA0065H"

# Example: Date of Birth extraction
r'\d{2}/\d{2}/\d{4}'           ->   "29/09/2001"
```

### Step 6 - JSON Response
Structured data is returned as a clean JSON response.

---

## Sample API Response

### PAN Card

```json
{
  "filename": "pan22.jpg",
  "document_type": "pan",
  "extracted_data": {
    "pan_number": "EAVPA0065H",
    "name": "RAVIRAJ SHANKAR ADE",
    "dob": "29/09/2001"
  },
  "message": "File processed successfully"
}
```

### Aadhaar Card

```json
{
  "filename": "aadhaar.jpg",
  "document_type": "aadhaar",
  "extracted_data": {
    "name": "Rahul Sharma",
    "dob": "15/03/1995",
    "gender": "Male",
    "aadhaar_number": "9876 5432 1098",
    "address": "123 MG Road, Pune, Maharashtra"
  },
  "message": "File processed successfully"
}
```

---

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/AadeRaviraj/Intelligent_Document_Extraction_Platform.git
cd document-extraction-platform
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Tesseract OCR

- Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
- Mac: brew install tesseract
- Linux: sudo apt install tesseract-ocr

### 4. Run FastAPI Backend

```bash
uvicorn app.main:app --reload
```

Backend runs at -> http://localhost:8000
API Docs available at -> http://localhost:8000/docs

### 5. Run Streamlit UI

```bash
streamlit run streamlit_app.py
```

UI runs at -> http://localhost:8501

---

## Requirements

```
fastapi
uvicorn
streamlit
pytesseract
pillow
python-multipart
```

Install all:
```bash
pip install -r requirements.txt
```

---

## Key Features

- OCR-based document reading (Tesseract)
- Multi-document classification (Aadhaar, PAN, DL, Passport)
- Regex-based intelligent field extraction
- Modular and clean backend architecture
- REST API with FastAPI and Swagger UI
- Simple file upload UI with Streamlit
- Easily extendable for new document types

---

## Design Decisions

### OCR with Tesseract
Tesseract converts image-based documents into machine-readable text, making further processing possible without ML models.

### Rule-Based Detection
Lightweight keyword matching is used instead of a heavy ML classification model, keeping the system fast and simple.

### Regex Extraction
Structured fields like document numbers, names, and dates follow predictable patterns. Regex handles this efficiently without needing an LLM.

### Modular Architecture
Code is split into clean layers:
- API Layer - handles HTTP requests and responses
- Service Layer - contains OCR, detection, and extraction logic
- Utility Layer - logging and helper functions

This separation makes the system scalable, testable, and maintainable.

---

## Future Enhancements

- LLM-based dynamic extraction for unstructured documents
- PostgreSQL database integration for storing results
- User authentication and access control
- Cloud deployment (AWS / Azure / GCP)
- Batch document processing
- Support for PDF documents
- Confidence score for extracted fields

---

## Author

Raviraj Aade
MCA Student | Python Developer | Backend & AI Enthusiast

---

## License

This project is for educational purposes.
