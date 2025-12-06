"""
PII (Personally Identifiable Information) Masking Module

Purpose: Remove or mask sensitive information from counseling chat transcripts
to protect client privacy. Uses regex patterns for common PII and spaCy NER
for names and other entities.

Critical: This module MUST be applied before any data storage, logging, or
model training to comply with privacy regulations (HIPAA, GDPR, etc.).

Design decision: Replace with generic tokens (e.g., [EMAIL], [PHONE]) rather
than removing entirely to preserve text structure for models.
"""

import re
from typing import Optional
import logging

logger = logging.getLogger(__name__)

# TODO: Install and import spaCy for Named Entity Recognition
# WHY: Better at identifying names and other entities than regex alone
# HINT: import spacy; nlp = spacy.load("en_core_web_sm")
# SECURITY: Ensure spaCy model is from trusted source, validate model version

# TODO: Initialize spaCy model (lazy loading recommended)
# WHY: Avoid loading heavy NLP model if not needed
# HINT: Use singleton pattern or module-level variable with None check
# SECURITY: Cache model securely, don't reload from untrusted paths

def mask_emails(text: str, replacement: str = "[EMAIL]") -> str:
    """
    Mask email addresses in text.
    
    Args:
        text: Input text that may contain email addresses
        replacement: Token to replace emails with
    
    Returns:
        Text with email addresses replaced
    
    Example:
        "Contact me at john@example.com" -> "Contact me at [EMAIL]"
    """
    # TODO: Implement regex pattern for email addresses
    # WHY: Email addresses are common PII that need masking
    # HINT: Pattern: r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    # SECURITY: Validate regex pattern to prevent ReDoS attacks, test with edge cases
    
    # TODO: Replace all matches with replacement token
    # WHY: Preserves text structure while removing sensitive info
    # HINT: Use re.sub() with the email pattern
    
    # TODO: Log count of emails masked (for auditing, but don't log the emails themselves)
    # WHY: Helps track how much PII was present for compliance reporting
    # HINT: Count matches before replacement, log the count only
    # SECURITY: Never log the actual email addresses or any PII
    
    raise NotImplementedError("mask_emails function needs to be implemented")


def mask_phones(text: str, replacement: str = "[PHONE]") -> str:
    """
    Mask phone numbers in text.
    
    Args:
        text: Input text that may contain phone numbers
        replacement: Token to replace phone numbers with
    
    Returns:
        Text with phone numbers replaced
    
    Handles various formats:
        - (123) 456-7890
        - 123-456-7890
        - 123.456.7890
        - +1 123 456 7890
    """
    # TODO: Implement regex patterns for common phone number formats
    # WHY: Phone numbers are sensitive PII with many format variations
    # HINT: Multiple patterns needed: US format, international, with/without extensions
    # SECURITY: Test patterns against edge cases, prevent ReDoS
    
    # TODO: Handle international formats if needed
    # WHY: Counseling sessions may include international numbers
    # HINT: Consider country-specific patterns or use library like phonenumbers
    # SECURITY: Validate phone number patterns don't match non-phone numeric sequences
    
    # TODO: Replace all matches with replacement token
    # WHY: Consistent masking approach across all PII types
    # HINT: Apply pattern to text, replace matches
    
    # TODO: Log count of phone numbers masked (no actual numbers)
    # WHY: Audit trail for privacy compliance
    # HINT: Count before replacement, log count only
    # SECURITY: Never log actual phone numbers
    
    raise NotImplementedError("mask_phones function needs to be implemented")


def mask_names(text: str, replacement: str = "[NAME]", use_spacy: bool = True) -> str:
    """
    Mask person names in text using spaCy NER.
    
    Args:
        text: Input text that may contain person names
        replacement: Token to replace names with
        use_spacy: Whether to use spaCy NER (more accurate) or regex fallback
    
    Returns:
        Text with person names replaced
    
    Note: spaCy is recommended for better accuracy, but requires model installation.
    """
    # TODO: Load spaCy model if use_spacy is True (lazy load)
    # WHY: Better accuracy for name detection than regex patterns
    # HINT: nlp = spacy.load("en_core_web_sm"); doc = nlp(text)
    # SECURITY: Validate spaCy model is from trusted source
    
    # TODO: Extract PERSON entities from spaCy NER
    # WHY: Identifies names that regex might miss (uncommon names, contexts)
    # HINT: [ent.text for ent in doc.ents if ent.label_ == "PERSON"]
    # SECURITY: Be cautious of false positives - validate entity labels
    
    # TODO: Replace identified names with replacement token
    # WHY: Removes sensitive identity information
    # HINT: Iterate through entities, replace in text (start from end to preserve indices)
    # SECURITY: Handle overlapping entities carefully
    
    # TODO: Implement regex fallback for common name patterns (if spaCy unavailable)
    # WHY: Allows function to work even without spaCy installed
    # HINT: Pattern for "Title First Last" format, but many false positives
    # SECURITY: Regex fallback has limited accuracy - prefer spaCy
    
    # TODO: Log count of names masked (no actual names)
    # WHY: Compliance and auditing requirements
    # HINT: Count entities before replacement, log count only
    # SECURITY: Never log actual names or any PII
    
    raise NotImplementedError("mask_names function needs to be implemented")


def mask_pii(text: str, mask_email: bool = True, mask_phone: bool = True, 
             mask_names: bool = True) -> str:
    """
    Apply all PII masking functions to text.
    
    Args:
        text: Input text containing potentially sensitive information
        mask_email: Whether to mask email addresses
        mask_phone: Whether to mask phone numbers
        mask_names: Whether to mask person names
    
    Returns:
        Text with all specified PII masked
    
    Apply in order: emails -> phones -> names (to avoid conflicts)
    """
    # TODO: Validate input text is string type
    # WHY: Prevents type errors in downstream functions
    # HINT: if not isinstance(text, str): raise TypeError
    # SECURITY: Handle None and empty strings gracefully
    
    # TODO: Apply email masking if enabled
    # WHY: Comprehensive PII removal
    # HINT: Call mask_emails() if mask_email is True
    # SECURITY: Apply all masking before any other processing
    
    # TODO: Apply phone masking if enabled
    # WHY: Complete PII protection
    # HINT: Call mask_phones() if mask_phone is True
    
    # TODO: Apply name masking if enabled
    # WHY: Protect identity information
    # HINT: Call mask_names() if mask_names is True
    
    # TODO: Return fully masked text
    # WHY: Provides clean text safe for storage and processing
    # HINT: Return the processed text string
    # SECURITY: Verify all masking was applied before returning
    
    raise NotImplementedError("mask_pii function needs to be implemented")

