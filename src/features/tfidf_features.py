"""
TF-IDF Feature Engineering Module

Purpose: Build TF-IDF vectorizers for baseline text classification models.
TF-IDF (Term Frequency-Inverse Document Frequency) converts text into numerical
vectors that can be used by traditional ML models (e.g., logistic regression, SVM).

Alternative approaches to consider:
- Word embeddings (Word2Vec, GloVe)
- Sentence embeddings (sentence-transformers)
- Pre-trained transformer embeddings (BERT, RoBERTa)
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from typing import List, Union
import pickle
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

# TODO: Implement build_tfidf_vectorizer function
# WHY: TF-IDF is a strong baseline for text classification with interpretable features
# HINT: Use sklearn.feature_extraction.text.TfidfVectorizer
# SECURITY: Validate input text length to prevent memory exhaustion
def build_tfidf_vectorizer(
    train_texts: List[str],
    max_features: int = 20000,
    min_df: int = 2,
    max_df: float = 0.95,
    ngram_range: tuple = (1, 2),
    lowercase: bool = True
) -> TfidfVectorizer:
    """
    Build and fit a TF-IDF vectorizer on training texts.
    
    Args:
        train_texts: List of training text documents
        max_features: Maximum number of features (vocabulary size)
        min_df: Minimum document frequency (ignore terms appearing in fewer docs)
        max_df: Maximum document frequency (ignore terms appearing in too many docs)
        ngram_range: Range of n-grams to include (1,2) means unigrams and bigrams
        lowercase: Whether to lowercase text (should match preprocessing)
    
    Returns:
        Fitted TfidfVectorizer ready to transform new texts
    
    Design notes:
    - max_features: Controls vocabulary size, balance between coverage and memory
    - min_df: Filters rare terms that might be noise or typos
    - max_df: Filters very common terms that don't discriminate well
    - ngram_range: Bigrams capture phrases ("mental health" better than "mental" + "health")
    
    Recommended defaults work well for most cases, tune based on dataset size.
    """
    # TODO: Validate input texts are list of strings
    # WHY: Prevents errors from incorrect input types
    # HINT: Check isinstance(train_texts, list) and all(isinstance(t, str) for t in train_texts)
    # SECURITY: Validate list length to prevent memory exhaustion
    
    # TODO: Initialize TfidfVectorizer with specified parameters
    # WHY: Configurable vectorizer allows tuning for different datasets
    # HINT: TfidfVectorizer(max_features=max_features, min_df=min_df, max_df=max_df, ...)
    
    # TODO: Fit the vectorizer on training texts
    # WHY: Vectorizer must learn vocabulary from training data
    # HINT: vectorizer.fit(train_texts)
    
    # TODO: Log vocabulary size and sample features (for debugging)
    # WHY: Helps verify vectorizer built correctly and understand feature space
    # HINT: Log len(vectorizer.vocabulary_) and sample feature names
    # SECURITY: Don't log actual text content, only statistics
    
    # TODO: Return fitted vectorizer
    # WHY: Can be reused for transforming validation/test sets
    # HINT: return vectorizer
    
    raise NotImplementedError("build_tfidf_vectorizer function needs to be implemented")


# TODO: Implement transform_texts function to vectorize new texts
# WHY: Need to transform test/validation data using fitted vectorizer
# HINT: Use vectorizer.transform() to get sparse matrix
# SECURITY: Validate input text lengths to prevent memory issues
def transform_texts(vectorizer: TfidfVectorizer, texts: List[str]):
    """
    Transform texts to TF-IDF vectors using a fitted vectorizer.
    
    Args:
        vectorizer: Fitted TfidfVectorizer from build_tfidf_vectorizer
        texts: List of texts to transform
    
    Returns:
        Sparse matrix of TF-IDF features (can convert to dense with .toarray() if needed)
    """
    # TODO: Validate vectorizer is fitted
    # WHY: Prevents errors from using unfitted vectorizer
    # HINT: Check hasattr(vectorizer, 'vocabulary_') or catch AttributeError
    # SECURITY: Validate vectorizer object type
    
    # TODO: Transform texts to TF-IDF vectors
    # WHY: Converts text to numerical features for model input
    # HINT: vectorizer.transform(texts) returns sparse matrix
    
    # TODO: Return transformed features
    # WHY: Features can be passed directly to sklearn models
    # HINT: Return the sparse matrix (or convert to dense if model requires)
    
    raise NotImplementedError("transform_texts function needs to be implemented")


# TODO: Implement save_vectorizer and load_vectorizer functions
# WHY: Need to persist vectorizer for inference pipeline
# HINT: Use pickle or joblib for serialization
# SECURITY: Validate file paths, ensure vectorizer files are not user-provided
def save_vectorizer(vectorizer: TfidfVectorizer, filepath: Union[str, Path]):
    """
    Save a fitted vectorizer to disk.
    
    Args:
        vectorizer: Fitted TfidfVectorizer to save
        filepath: Path where to save the vectorizer
    """
    # TODO: Validate filepath is writable
    # WHY: Prevents silent failures
    # HINT: Check parent directory exists and is writable
    # SECURITY: Validate filepath to prevent arbitrary file writes
    
    # TODO: Serialize and save vectorizer
    # WHY: Need to reuse vectorizer for inference without retraining
    # HINT: Use pickle.dump() or joblib.dump() (joblib is more efficient for sklearn objects)
    # SECURITY: Never load pickles from untrusted sources
    
    raise NotImplementedError("save_vectorizer function needs to be implemented")


def load_vectorizer(filepath: Union[str, Path]) -> TfidfVectorizer:
    """
    Load a saved vectorizer from disk.
    
    Args:
        filepath: Path to saved vectorizer file
    
    Returns:
        Loaded TfidfVectorizer
    """
    # TODO: Validate filepath exists
    # WHY: Prevents FileNotFoundError
    # HINT: Use Path(filepath).exists()
    # SECURITY: Validate filepath is in allowed directory, not user-provided
    
    # TODO: Deserialize and load vectorizer
    # WHY: Restore vectorizer for inference
    # HINT: Use pickle.load() or joblib.load()
    # SECURITY: Only load vectorizers from trusted sources, validate file integrity
    
    # TODO: Validate loaded object is TfidfVectorizer
    # WHY: Ensures correct object type loaded
    # HINT: Check isinstance(loaded, TfidfVectorizer)
    
    raise NotImplementedError("load_vectorizer function needs to be implemented")

