"""
Baseline Model Implementation

Purpose: Simple baseline classifier using TF-IDF features and traditional ML models
(logistic regression, SVM, random forest). Serves as a benchmark to compare against
more complex deep learning models.

Why baseline first:
- Fast to train and iterate
- Interpretable (feature importance)
- Strong performance on many text tasks
- Good for validating data pipeline before complex models
"""

from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from typing import Optional, Dict, Any
import numpy as np
import pickle
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

# TODO: Import TF-IDF vectorizer builder from features module
# WHY: Reuse feature engineering pipeline
# HINT: from src.features.tfidf_features import build_tfidf_vectorizer, transform_texts
# SECURITY: Validate imported functions are from trusted modules

class BaselineModel:
    """
    Baseline classifier using TF-IDF + traditional ML model.
    
    Supports multiple model types:
    - logistic_regression: Fast, interpretable, good default
    - svm: Can be more accurate but slower
    - random_forest: Non-linear, robust to outliers
    """
    
    def __init__(
        self,
        model_type: str = "logistic_regression",
        max_features: int = 20000,
        class_weight: Optional[str] = "balanced",
        random_state: int = 42
    ):
        """
        Initialize baseline model.
        
        Args:
            model_type: Type of classifier ("logistic_regression", "svm", "random_forest")
            max_features: Maximum TF-IDF features
            class_weight: How to handle class imbalance ("balanced" recommended)
            random_state: Random seed for reproducibility
        """
        # TODO: Initialize model attributes
        # WHY: Store configuration for model training
        # HINT: Store model_type, max_features, class_weight, random_state as instance vars
        
        # TODO: Create sklearn Pipeline with TF-IDF + classifier
        # WHY: Pipeline ensures consistent preprocessing and model workflow
        # HINT: Pipeline([('tfidf', TfidfVectorizer(...)), ('clf', classifier)])
        # SECURITY: Validate model_type is from allowed list to prevent code injection
        
        # TODO: Select classifier based on model_type
        # WHY: Different models have different strengths for text classification
        # HINT: Use if/elif to create LogisticRegression, SVC, or RandomForestClassifier
        # SECURITY: Only allow predefined model types
        
        # TODO: Configure class_weight parameter for imbalanced datasets
        # WHY: Mental health categories may be imbalanced (more anxiety than grief)
        # HINT: Pass class_weight to classifier, use "balanced" for automatic weighting
        # SECURITY: Validate class_weight value is safe
        
        raise NotImplementedError("BaselineModel.__init__ needs to be implemented")
    
    
    def fit(self, X_train: list, y_train: np.ndarray):
        """
        Train the baseline model.
        
        Args:
            X_train: List of training text documents
            y_train: Training labels (numpy array)
        
        Returns:
            self (for method chaining)
        """
        # TODO: Validate input shapes match
        # WHY: Prevents dimension mismatch errors
        # HINT: Check len(X_train) == len(y_train)
        # SECURITY: Validate input sizes to prevent memory exhaustion
        
        # TODO: Fit the sklearn pipeline
        # WHY: Trains both vectorizer and classifier in one step
        # HINT: self.pipeline.fit(X_train, y_train)
        
        # TODO: Log training completion and model info
        # WHY: Confirms training succeeded and provides debugging info
        # HINT: Log model type, number of features, number of classes
        # SECURITY: Don't log training data content
        
        raise NotImplementedError("BaselineModel.fit needs to be implemented")
    
    
    def predict(self, X: list) -> np.ndarray:
        """
        Predict class labels for texts.
        
        Args:
            X: List of text documents to predict
        
        Returns:
            Array of predicted class labels
        """
        # TODO: Use pipeline to predict
        # WHY: Pipeline handles TF-IDF transformation automatically
        # HINT: self.pipeline.predict(X)
        # SECURITY: Validate input X is list of strings
        
        raise NotImplementedError("BaselineModel.predict needs to be implemented")
    
    
    def predict_proba(self, X: list) -> np.ndarray:
        """
        Predict class probabilities for texts.
        
        Args:
            X: List of text documents to predict
        
        Returns:
            Array of shape (n_samples, n_classes) with class probabilities
        """
        # TODO: Use pipeline to predict probabilities
        # WHY: Probabilities useful for confidence scores and calibration
        # HINT: self.pipeline.predict_proba(X)
        # SECURITY: Validate output probabilities sum to 1 (sanity check)
        
        raise NotImplementedError("BaselineModel.predict_proba needs to be implemented")
    
    
    def get_feature_importance(self, top_n: int = 20) -> Dict[str, float]:
        """
        Get most important features for interpretability.
        
        Args:
            top_n: Number of top features to return
        
        Returns:
            Dictionary mapping feature names to importance scores
        
        Only works for logistic regression and random forest.
        """
        # TODO: Extract feature names from TF-IDF vectorizer
        # WHY: Need feature names to interpret importance scores
        # HINT: vectorizer.get_feature_names_out() or vectorizer.get_feature_names()
        
        # TODO: Extract feature importance from classifier
        # WHY: Understand which words/phrases drive predictions
        # HINT: Use coef_[0] for logistic regression, feature_importances_ for random forest
        # SECURITY: Validate classifier supports feature importance
        
        # TODO: Sort and return top N features
        # WHY: Most important features are most useful for interpretation
        # HINT: Sort by absolute importance, return top_n
        
        raise NotImplementedError("BaselineModel.get_feature_importance needs to be implemented")
    
    
    def save(self, filepath: Union[str, Path]):
        """
        Save trained model to disk.
        
        Args:
            filepath: Path where to save the model
        """
        # TODO: Validate filepath
        # WHY: Prevent errors from invalid paths
        # HINT: Check parent directory exists and is writable
        # SECURITY: Validate filepath to prevent arbitrary writes
        
        # TODO: Save model using pickle or joblib
        # WHY: Persist model for inference without retraining
        # HINT: Use joblib.dump() for sklearn models (more efficient than pickle)
        # SECURITY: Never load models from untrusted sources
        
        raise NotImplementedError("BaselineModel.save needs to be implemented")
    
    
    @classmethod
    def load(cls, filepath: Union[str, Path]) -> 'BaselineModel':
        """
        Load a saved model from disk.
        
        Args:
            filepath: Path to saved model file
        
        Returns:
            Loaded BaselineModel instance
        """
        # TODO: Validate filepath exists
        # WHY: Prevent FileNotFoundError
        # HINT: Path(filepath).exists()
        # SECURITY: Only load from trusted file paths
        
        # TODO: Load model using pickle or joblib
        # WHY: Restore trained model for inference
        # HINT: joblib.load(filepath)
        # SECURITY: Validate loaded object is BaselineModel instance
        
        raise NotImplementedError("BaselineModel.load needs to be implemented")

