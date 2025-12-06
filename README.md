# Mental Health Classification from Counseling Chats

A research-to-production machine learning system for classifying mental health categories (depression, anxiety, grief, stress, etc.) from counseling chat transcripts. This project includes data preprocessing, multiple model implementations (baseline, LSTM, BERT), evaluation metrics, model explainability, and MLOps infrastructure.

## ⚠️ Important Disclaimers

**This tool is for research purposes only.**

- NOT a substitute for professional mental health diagnosis or treatment
- Model predictions should always be reviewed by qualified mental health professionals
- Requires appropriate IRB approval before using human subjects data
- See [Ethics and Privacy Guidelines](docs/ethics_and_privacy.md) for detailed requirements

## Features

- **Data Pipeline**: Loading, preprocessing, and PII masking for counseling transcripts
- **Multiple Models**: Baseline (TF-IDF + sklearn), LSTM, and BERT fine-tuning
- **Evaluation**: Comprehensive metrics, confusion matrices, calibration curves
- **Explainability**: LIME, SHAP, and BERT attention visualization
- **Inference API**: FastAPI server for production deployment
- **Web Interface**: Streamlit demo application
- **MLOps**: Docker, CI/CD, experiment tracking support

## Project Structure

```
mental-health-classifier/
├── data/                 # Data directories (raw, processed)
├── configs/             # Configuration files (training, deployment)
├── docs/                # Documentation (model cards, ethics guidelines)
├── notebooks/           # Jupyter notebooks for EDA and experiments
├── src/
│   ├── data/           # Data loading and preprocessing
│   ├── features/       # Feature engineering (TF-IDF)
│   ├── models/         # Model implementations
│   ├── inference/      # Prediction and API server
│   └── utils/          # Utility functions
├── webapp/             # Streamlit web application
├── tests/              # Unit and integration tests
├── infra/              # Docker and infrastructure files
└── ci/                 # CI/CD pipeline configuration
```

## Quick Start

### Prerequisites

- Python 3.9+
- pip or conda for package management
- (Optional) CUDA-capable GPU for LSTM/BERT training

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd mental-health-classifier
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install additional dependencies for specific models:
```bash
# For spaCy NER (PII masking)
python -m spacy download en_core_web_sm
```

### Configuration

1. Copy and configure environment variables:
```bash
cp .env.example .env
# Edit .env with your settings
```

2. Configure training settings:
```bash
# Edit configs/training.yaml with your data paths and hyperparameters
```

### Data Preparation

1. Place your data in `data/raw/` directory
2. Expected format: CSV with columns `session_id`, `speaker`, `timestamp`, `text`, `label`
3. See `data/README.md` for detailed data format requirements

### Training a Model

```bash
# Train baseline model
python src/train.py --config configs/training.yaml --model baseline

# Train BERT model
python src/train.py --config configs/training.yaml --model bert
```

### Running Inference API

```bash
# Start FastAPI server
uvicorn src.inference.server:app --host 0.0.0.0 --port 8000
```

### Running Web Application

```bash
# Start Streamlit app
streamlit run webapp/streamlit_app.py
```

## Usage Examples

### Training

```python
from src.train import train_model
import yaml

# Load configuration
with open('configs/training.yaml') as f:
    config = yaml.safe_load(f)

# Train model
train_model(config)
```

### Inference

```python
from src.inference.predictor import Predictor

# Load model
predictor = Predictor(
    model_path="models/baseline_model.pkl",
    model_type="baseline"
)

# Make prediction
result = predictor.predict("I've been feeling really anxious lately...")
print(f"Predicted: {result['prediction']}")
print(f"Confidence: {result['confidence']}")
```

### API Usage

```bash
# Single prediction
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"text": "I have been struggling with motivation..."}'

# Batch prediction
curl -X POST "http://localhost:8000/predict/batch" \
  -H "Content-Type: application/json" \
  -d '{"texts": ["Text 1...", "Text 2..."]}'
```

## Model Implementations

### Baseline Model
- TF-IDF features + scikit-learn classifier (Logistic Regression, SVM, or Random Forest)
- Fast training and inference
- Interpretable feature importance
- Good starting point for baseline performance

### LSTM Model
- Bidirectional LSTM with attention mechanism
- Captures sequential dependencies
- Pre-trained word embeddings support
- Better context understanding than bag-of-words

### BERT Model
- Fine-tuned BERT (or RoBERTa, DistilBERT) for classification
- State-of-the-art performance
- Contextual understanding
- Longer training time, better accuracy

## Development

### Running Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_preprocessing.py

# Run with coverage
pytest --cov=src tests/
```

### Code Style

```bash
# Format code
black src/ tests/

# Lint code
flake8 src/ tests/
```

### Docker Build

```bash
# Build Docker image
docker build -f infra/Dockerfile -t mental-health-classifier .

# Run with Docker Compose
docker-compose -f infra/docker-compose.yml up
```

## Configuration

See configuration files in `configs/`:
- `training.yaml`: Training hyperparameters and data paths
- `deployment.yaml`: API server and deployment settings

## Documentation

- [Model Card Template](docs/model_card_template.md): Template for documenting trained models
- [Ethics and Privacy Guidelines](docs/ethics_and_privacy.md): Critical privacy and ethics requirements
- [Data Documentation](data/README.md): Data format and preparation guidelines

## Security and Privacy

**Critical**: This system processes sensitive mental health data. 

- PII masking is required before any processing
- Never log or store unmasked text
- Ensure appropriate IRB approval and data use agreements
- Follow HIPAA/GDPR requirements if applicable
- See [Ethics and Privacy Guidelines](docs/ethics_and_privacy.md) for detailed requirements

## Contributing

1. Read the [Ethics and Privacy Guidelines](docs/ethics_and_privacy.md) first
2. Ensure all tests pass
3. Follow code style guidelines
4. Update documentation as needed
5. Submit pull request with clear description

## License

[TODO: Add license information]

## Citation

If you use this code in your research, please cite:

```
[TODO: Add citation information]
```

## Acknowledgments

- [TODO: Add acknowledgments]

## Support

For questions or issues:
- Open an issue on GitHub
- Contact: [TODO: Add contact information]

---

**Remember**: This tool is for research purposes only. Always ensure appropriate ethical approvals and data use agreements are in place before use.

