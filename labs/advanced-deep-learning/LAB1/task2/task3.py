import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
from sklearn.feature_extraction.text import TfidfVectorizer
from torchtext.data.utils import get_tokenizer
import numpy as np
import nltk
import ssl
#workaround certificate verification issue
ssl._create_default_https_context = ssl._create_unverified_context
nltk.download('punkt')

class TokenPredictionAutoencoder(nn.Module):
    def __init__(self, input_size, hidden_size, vocab_size):
        super(TokenPredictionAutoencoder, self).__init__()
        self.encoder = nn.Linear(input_size, hidden_size)
        self.decoder = nn.Linear(hidden_size, input_size)
        self.output_layer = nn.Linear(input_size, vocab_size)  # New output layer for token prediction

    def forward(self, x):
        x = self.encoder(x)
        x = torch.relu(x)
        x = self.decoder(x)
        x = torch.relu(x)
        x = self.output_layer(x)  # Output layer for token prediction
        return x

def main():
    train_file = 'train.txt'
    test_file = 'test.txt'

    tokenizer = get_tokenizer('basic_english')

    # Load train data
    with open(train_file, 'r') as train_iter:
        train_data_raw = train_iter.readlines()

    # Transform train data using TF-IDF vectorizer
    train_data = [' '.join(tokenizer(sentence)) for sentence in train_data_raw]
    word_vectorizer = TfidfVectorizer()
    word_vectorizer.fit(train_data)
    train_data = word_vectorizer.transform(train_data).todense()

    # Convert data to PyTorch tensors
    train_dataset = TensorDataset(torch.tensor(train_data, dtype=torch.float))

    # Load test data
    with open(test_file, 'r') as test_iter:
        test_data_raw = test_iter.readlines()

    # Transform test data using TF-IDF vectorizer
    test_data = [' '.join(tokenizer(sentence)) for sentence in test_data_raw]
    test_data = word_vectorizer.transform(test_data).todense()

    # Convert data to PyTorch tensors
    test_dataset = TensorDataset(torch.tensor(test_data, dtype=torch.float))

    # Define batch size and other parameters
    BATCH_SIZE = 32
    input_size = train_data.shape[1]  # Get input size dynamically
    hidden_size = 200

    # Create DataLoader for train and test datasets
    train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=BATCH_SIZE, shuffle=False)

    # Vocabulary size for output layer
    vocab_size = len(word_vectorizer.vocabulary_)

    # Initialize the model
    model = TokenPredictionAutoencoder(input_size, hidden_size, vocab_size)

    # Define the loss function (Cross Entropy Loss)
    criterion = nn.CrossEntropyLoss()

    # Define the optimizer
    optimizer = torch.optim.Adam(model.parameters())

    # Training loop
    epochs = 1
    for epoch in range(epochs):
        total_loss = 0.0
        for batch_idx, X in enumerate(train_loader):
            optimizer.zero_grad()
            output = model(X[0])  # Forward pass
            # Reshape output and target to match CrossEntropyLoss input requirements
            output = output.view(-1, vocab_size)
            target = torch.argmax(X[0], dim=1)
            loss = criterion(output, target)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
        print(f'Training Epoch: {epoch + 1}/{epochs}, Avg. Loss: {total_loss / len(train_loader):.4f}')

    print("Training complete.")

    # Testing loop
    model.eval()
    test_loss = 0.0
    with torch.no_grad():
        for batch_idx, X_test in enumerate(test_loader):
            output_test = model(X_test[0])  # Forward pass
            output_test = output_test.view(-1, vocab_size)
            target_test = torch.argmax(X_test[0], dim=1)
            loss_test = criterion(output_test, target_test)
            test_loss += loss_test.item()

    print(f"Test Avg. Loss: {test_loss / len(test_loader):.4f}")

if __name__ == "__main__":
    main()

