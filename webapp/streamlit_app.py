"""
Streamlit Web Application

Purpose: Interactive web interface for mental health classification demo.
Allows users to input counseling chat text and see predictions with explanations.

Features:
- Text input and prediction
- Confidence scores and probabilities
- Model explanations (LIME/SHAP)
- Batch prediction interface
- Admin panel for flagged items (optional)

Security notes:
- Never store or log user input (contains sensitive mental health data)
- Display appropriate disclaimers about model limitations
- Consider adding authentication for production use
"""

import streamlit as st
import requests
from typing import Dict, List, Optional
import json
import logging

# TODO: Import visualization libraries if needed
# WHY: Display SHAP plots and other explanations
# HINT: import matplotlib.pyplot as plt; import shap
# SECURITY: Validate visualization outputs don't leak data

logger = logging.getLogger(__name__)

# TODO: Configure Streamlit page
# WHY: Set page title and layout
# HINT: st.set_page_config(page_title="Mental Health Classifier", layout="wide")
# SECURITY: Validate configuration values

# TODO: Set API endpoint URL (from environment or config)
# WHY: Connect to FastAPI inference server
# HINT: API_URL = st.secrets.get("API_URL", "http://localhost:8000")
# SECURITY: Validate API URL is trusted, use HTTPS in production

# TODO: Add disclaimer banner at top
# WHY: Important legal and ethical disclaimers
# HINT: st.warning("⚠️ DISCLAIMER: This tool is for research purposes only. Not a substitute for professional mental health diagnosis or treatment.")
# SECURITY: Include appropriate disclaimers about limitations and data privacy

def call_api_prediction(text: str, api_url: str) -> Dict:
    """
    Call FastAPI prediction endpoint.
    
    Args:
        text: Input text to classify
        api_url: Base URL of API
    
    Returns:
        Prediction response dictionary
    """
    # TODO: Validate input text
    # WHY: Prevent empty or invalid inputs
    # HINT: if not text or not text.strip(): raise ValueError
    # SECURITY: Validate text length and content
    
    # TODO: Make POST request to /predict endpoint
    # WHY: Get prediction from API
    # HINT: response = requests.post(f"{api_url}/predict", json={"text": text}, timeout=10)
    # SECURITY: Validate API response, handle errors gracefully
    
    # TODO: Handle API errors
    # WHY: Graceful error handling
    # HINT: response.raise_for_status() or handle HTTPError
    # SECURITY: Don't expose internal API errors to users
    
    # TODO: Parse and return response JSON
    # WHY: Extract prediction data
    # HINT: return response.json()
    
    raise NotImplementedError("call_api_prediction function needs to be implemented")


def call_api_batch(texts: List[str], api_url: str) -> Dict:
    """
    Call FastAPI batch prediction endpoint.
    
    Args:
        texts: List of texts to classify
        api_url: Base URL of API
    
    Returns:
        Batch prediction response dictionary
    """
    # TODO: Validate input texts list
    # WHY: Prevent invalid batch requests
    # HINT: if not texts or len(texts) == 0: raise ValueError
    # SECURITY: Validate batch size limits
    
    # TODO: Make POST request to /predict/batch endpoint
    # WHY: Get batch predictions
    # HINT: response = requests.post(f"{api_url}/predict/batch", json={"texts": texts}, timeout=30)
    # SECURITY: Validate response and handle errors
    
    # TODO: Parse and return response
    # WHY: Extract batch predictions
    # HINT: return response.json()
    
    raise NotImplementedError("call_api_batch function needs to be implemented")


def main():
    """Main Streamlit application."""
    
    # TODO: Add page title and header
    # WHY: Clear interface identification
    # HINT: st.title("Mental Health Classification Demo")
    # SECURITY: Include appropriate disclaimers
    
    # TODO: Create sidebar for navigation
    # WHY: Organize different app sections
    # HINT: page = st.sidebar.selectbox("Navigation", ["Single Prediction", "Batch Prediction", "About"])
    # SECURITY: Validate page selection
    
    # TODO: Single Prediction page
    # WHY: Main functionality for individual text classification
    # HINT: if page == "Single Prediction": ...
    
    # TODO: Add text input area
    # WHY: User enters counseling chat text
    # HINT: text_input = st.text_area("Enter counseling chat text:", height=200, max_chars=10000)
    # SECURITY: Validate input length, add character counter
    
    # TODO: Add prediction button
    # WHY: Trigger prediction when user clicks
    # HINT: if st.button("Classify"): ...
    
    # TODO: Call API and get prediction
    # WHY: Get model prediction
    # HINT: result = call_api_prediction(text_input, API_URL)
    # SECURITY: Handle API errors gracefully, don't expose internal errors
    
    # TODO: Display prediction result
    # WHY: Show user the classification
    # HINT: st.success(f"Predicted category: {result['prediction']}")
    # HINT: st.metric("Confidence", f"{result['confidence']:.2%}")
    # SECURITY: Validate result structure before displaying
    
    # TODO: Display probability distribution (bar chart)
    # WHY: Show confidence across all categories
    # HINT: st.bar_chart(result['probabilities']) if 'probabilities' in result
    # SECURITY: Validate probabilities are valid
    
    # TODO: Add explanation section (expandable)
    # WHY: Show why model made this prediction
    # HINT: with st.expander("View Explanation"): display explanation
    # SECURITY: Ensure explanation doesn't contain sensitive information
    
    # TODO: Batch Prediction page
    # WHY: Allow multiple texts to be classified at once
    # HINT: if page == "Batch Prediction": ...
    
    # TODO: Add text input for batch (multiple text areas or file upload)
    # WHY: Accept multiple inputs
    # HINT: Option 1: Multiple text areas; Option 2: File upload (CSV/text file)
    # SECURITY: Validate file uploads, limit file size
    
    # TODO: Process batch and display results in table
    # WHY: Show all predictions together
    # HINT: results_df = pd.DataFrame(results); st.dataframe(results_df)
    # SECURITY: Validate batch size limits
    
    # TODO: Add download button for batch results
    # WHY: Allow users to save predictions
    # HINT: st.download_button("Download Results", csv_data, file_name="predictions.csv")
    # SECURITY: Ensure downloaded data doesn't contain original sensitive text
    
    # TODO: About page
    # WHY: Provide information about the model and usage
    # HINT: if page == "About": st.markdown(...)
    # SECURITY: Include appropriate disclaimers and limitations
    
    # TODO: Display model information
    # WHY: Users should understand what they're using
    # HINT: Call /model/info endpoint, display model type and version
    # SECURITY: Don't reveal sensitive training details
    
    # TODO: Add footer with disclaimers and links
    # WHY: Legal and ethical requirements
    # HINT: st.markdown("---"); st.caption("⚠️ Research tool only. Not a substitute for professional care.")
    # SECURITY: Include privacy notice and data handling information
    
    raise NotImplementedError("main function needs to be implemented")


# TODO: Add session state initialization
# WHY: Manage application state across interactions
# HINT: if 'predictions' not in st.session_state: st.session_state.predictions = []
# SECURITY: Don't store sensitive user input in session state

# TODO: Add error handling wrapper
# WHY: Graceful error handling for better UX
# HINT: try/except blocks around API calls with user-friendly error messages
# SECURITY: Don't expose internal errors, log errors server-side only

if __name__ == "__main__":
    main()

