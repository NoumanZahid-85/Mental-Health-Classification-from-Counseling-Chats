"""
Configuration Utilities

Purpose: Load and validate configuration files (YAML, JSON).
Provides centralized configuration management.
"""

import yaml
import json
from pathlib import Path
from typing import Dict, Any, Union
import logging

logger = logging.getLogger(__name__)

def load_config(config_path: Union[str, Path]) -> Dict[str, Any]:
    """
    Load configuration from YAML or JSON file.
    
    Args:
        config_path: Path to configuration file
    
    Returns:
        Configuration dictionary
    
    Raises:
        FileNotFoundError: If config file doesn't exist
        ValueError: If config file format is invalid
    """
    # TODO: Validate config_path exists
    # WHY: Provide clear error if file is missing
    # HINT: if not Path(config_path).exists(): raise FileNotFoundError(...)
    # SECURITY: Validate config_path is in allowed directory
    
    # TODO: Determine file type from extension
    # WHY: Support both YAML and JSON
    # HINT: ext = Path(config_path).suffix.lower()
    
    # TODO: Load YAML file
    # WHY: YAML is human-readable and commonly used for config
    # HINT: if ext in ['.yaml', '.yml']: with open(config_path) as f: config = yaml.safe_load(f)
    # SECURITY: Use yaml.safe_load(), not yaml.load() to prevent code execution
    
    # TODO: Load JSON file
    # WHY: JSON is also commonly used
    # HINT: elif ext == '.json': with open(config_path) as f: config = json.load(f)
    
    # TODO: Validate configuration structure
    # WHY: Catch configuration errors early
    # HINT: Check for required keys, validate types
    # SECURITY: Validate config structure to prevent injection
    
    # TODO: Return configuration dictionary
    # WHY: Provide loaded config to calling code
    # HINT: return config
    
    raise NotImplementedError("load_config function needs to be implemented")

