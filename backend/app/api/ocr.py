from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from PIL import Image
import io
import json
import re

from ..core.database import get_db
from ..models.user import User
from .auth import get_current_user

router = APIRouter()

# Google Cloud Vision - optional
try:
    from google.cloud import vision
    vision_client = vision.ImageAnnotatorClient()
    OCR_AVAILABLE = True
except:
    vision_client = None
    OCR_AVAILABLE = False

@router.post("/scan-receipt")
async def scan_receipt(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Scan receipt and extract transaction data using OCR"""
    
    try:
        # Read image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        # Simple mock extraction if Vision API not available
        if not OCR_AVAILABLE:
            return {
                "success": True,
                "extracted_data": {
                    "raw_text": "OCR service not configured. This is a demo response.",
                    "amount": 450.0,
                    "merchant": "Store Name",
                    "date": None,
                    "items": []
                },
                "suggested_transaction": {
                    "type": "expense",
                    "amount": 450.0,
                    "category": "shopping",
                    "merchant": "Store Name",
                    "description": "Receipt scan (demo mode)",
                    "notes": "OCR service not configured"
                }
            }
        
        # Use Google Cloud Vision API
        vision_image = vision.Image(content=contents)
        
        # Perform text detection
        response = vision_client.text_detection(image=vision_image)
        texts = response.text_annotations
        
        if not texts:
            raise HTTPException(status_code=400, detail="No text found in image")
        
        # Extract full text
        full_text = texts[0].description
        
        # Parse receipt data using simple pattern matching
        lines = full_text.split('\n')
        
        extracted_data = {
            "raw_text": full_text,
            "amount": None,
            "merchant": None,
            "date": None,
            "items": []
        }
        
        # Simple extraction logic (can be enhanced with AI)
        for line in lines:
            # Look for amount patterns
            if any(keyword in line.lower() for keyword in ['total', 'amount', 'paid']):
                amounts = re.findall(r'₹?\s*(\d+\.?\d*)', line)
                if amounts:
                    extracted_data["amount"] = float(amounts[-1])
            
            # First non-empty line often is merchant name
            if not extracted_data["merchant"] and line.strip() and len(line) > 3:
                extracted_data["merchant"] = line.strip()
        
        # Suggest transaction
        suggested_transaction = {
            "type": "expense",
            "amount": extracted_data["amount"] or 0,
            "category": "shopping",
            "merchant": extracted_data["merchant"],
            "description": f"Receipt from {extracted_data['merchant']}",
            "notes": "Scanned from receipt"
        }
        
        return {
            "success": True,
            "extracted_data": extracted_data,
            "suggested_transaction": suggested_transaction
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OCR processing failed: {str(e)}")

@router.post("/extract-text")
async def extract_text(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
):
    """Simple text extraction from image"""
    
    try:
        contents = await file.read()
        
        # Use Google Cloud Vision
        client = vision.ImageAnnotatorClient()
        image = vision.Image(content=contents)
        
        response = client.text_detection(image=image)
        texts = response.text_annotations
        
        if texts:
            return {
                "text": texts[0].description,
                "success": True
            }
        else:
            return {
                "text": "",
                "success": False,
                "message": "No text found"
            }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Text extraction failed: {str(e)}")
