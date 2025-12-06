# Data Directory

This directory contains datasets for the mental health classification project.

## Directory Structure

```
data/
├── raw/              # Raw, unprocessed data (NEVER commit raw data to git)
├── processed/        # Preprocessed data after PII masking and normalization
└── README.md         # This file
```

## Data Format

### Expected Input Format

The system expects CSV files with the following columns:

| Column | Type | Description | Required |
|--------|------|-------------|----------|
| `session_id` | string/int | Unique identifier for counseling session | Yes |
| `speaker` | string | Who is speaking (e.g., "counselor", "client", "system") | Yes |
| `timestamp` | datetime | When the utterance occurred | Yes |
| `text` | string | The actual message/utterance content | Yes |
| `label` | string/int | Mental health category (e.g., "depression", "anxiety") | Yes |

### Example Data

```csv
session_id,speaker,timestamp,text,label
session_001,client,2023-01-15 10:00:00,"I've been feeling really down lately",depression
session_001,counselor,2023-01-15 10:00:05,"I understand. Can you tell me more?",depression
session_001,client,2023-01-15 10:00:10,"I can't find motivation for anything",depression
session_002,client,2023-01-15 11:00:00,"I've been having panic attacks",anxiety
```

## Data Preparation Steps

### 1. Raw Data Placement

Place your raw data files in `data/raw/` directory.

**⚠️ IMPORTANT**: 
- Never commit raw data files to git (add to `.gitignore`)
- Raw data may contain PII - handle securely
- Ensure appropriate data use agreements and IRB approval

### 2. Data Loading

Use `src/data/load.py` to load datasets:

```python
from src.data.load import load_dataset

# Load from local CSV
df = load_dataset("data/raw/counseling_chats.csv", source="local")

# Load from HuggingFace dataset (if using)
df = load_dataset("dataset-name", source="huggingface")
```

### 3. Data Preprocessing

The preprocessing pipeline includes:
- PII masking (emails, phones, names)
- Text normalization
- Session-level aggregation (optional)

See `src/data/preprocess.py` for details.

### 4. Processed Data

After preprocessing, save processed data to `data/processed/`:

```python
# After preprocessing
processed_df.to_csv("data/processed/train.csv", index=False)
```

## Label Categories

Expected mental health categories:

- `depression`
- `anxiety`
- `grief`
- `stress`
- `[TODO: Add other categories as needed]`

Labels should be consistent across train/validation/test splits.

## Data Splits

Recommended data split:
- Training: 70-80%
- Validation: 10-15%
- Test: 10-15%

Maintain class balance across splits.

## Privacy and Security

### PII Masking

**ALL data must have PII masked before processing:**

- Email addresses → `[EMAIL]`
- Phone numbers → `[PHONE]`
- Person names → `[NAME]`
- Addresses → `[ADDRESS]`

Use `src/data/pii_masking.py` functions before any processing.

### Data Storage

- Store raw data only in encrypted, access-controlled locations
- Never log or store unmasked text
- Follow institutional data retention policies
- Ensure HIPAA/GDPR compliance if applicable

### Data Sharing

- Never share raw counseling transcripts
- Only share aggregated, anonymized results
- Ensure data use agreements are in place

See [Ethics and Privacy Guidelines](../docs/ethics_and_privacy.md) for detailed requirements.

## Data Validation

Before training, validate your data:

```python
# TODO: Add data validation checklist
- [ ] All required columns present
- [ ] No missing values in required columns
- [ ] Labels match expected categories
- [ ] PII masking applied
- [ ] Text normalization applied
- [ ] Session IDs are consistent
- [ ] Class distribution is reasonable
```

## Sample Data

A small sample dataset is provided in `tests/fixtures/sample_data.csv` for testing purposes. This contains synthetic, anonymized examples and is safe for version control.

## Data Sources

[TODO: Document data sources if applicable]
- Describe where data comes from
- Include data use agreements
- Document IRB approval if applicable

## Troubleshooting

### Common Issues

1. **Missing columns**: Ensure CSV has all required columns
2. **Encoding issues**: Use UTF-8 encoding for CSV files
3. **PII in data**: Apply PII masking before any processing
4. **Class imbalance**: Consider class weighting or resampling

### Getting Help

For data-related questions:
- Check preprocessing functions in `src/data/`
- Review example data in `tests/fixtures/`
- Open an issue on GitHub

---

**Remember**: Handle all data securely and ensure appropriate permissions and approvals before use.

