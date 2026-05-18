# Sign Language BiRNN

PyTorch BiLSTM model for classifying sign-language or gesture sequences represented as frame-level coordinate features.

## Highlights

- Custom `Dataset` class for text-based coordinate sequences.
- Label encoding and train/validation splitting.
- Padding collate function for variable-length sequences.
- BiLSTM classifier with dropout.
- Class-weighted loss, gradient clipping, and accuracy tracking.

## Data

The original dataset and trained `.pth` checkpoints are not included to keep the repository lightweight. The notebook expects a folder of sequence `.txt` files when rerun.

