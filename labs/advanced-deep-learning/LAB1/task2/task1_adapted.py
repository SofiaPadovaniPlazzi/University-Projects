import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import TensorDataset, DataLoader, Dataset
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from nltk import word_tokenize
from nltk.corpus import stopwords
import math
from torchtext.data.utils import get_tokenizer
from torchtext.vocab import build_vocab_from_iterator
import nltk
nltk.download('punkt')         # only needed first time
nltk.download('stopwords')     # only needed first time


# Define a custom dataset
class MyDataset(Dataset):
    def __init__(self, X, y):
        self.X = X
        self.y = y

    def __len__(self):
        return len(self.X)

    def __getitem__(self, idx):
        return self.X[idx], self.y[idx]

# Define a simple neural network model
class SimpleNN(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super(SimpleNN, self).__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.fc2 = nn.Linear(hidden_size, output_size)
        self.relu = nn.ReLU()
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        x = self.sigmoid(x)
        return x

def data_process(raw_text_iter, vocab):
    data = [torch.tensor(vocab(tokenizer(item)), dtype=torch.long) for item in raw_text_iter]
    return torch.cat(tuple(filter(lambda t: t.numel() > 0, data)))

def train(model, criterion, optimizer, train_loader, val_loader, epochs, device):
    model.train()
    train_loss_history = []
    val_loss_history = []
    for epoch in range(epochs):
        train_loss = 0.0
        for X, y in train_loader:
            X, y = X.to(device), y.to(device)
            optimizer.zero_grad()
            output = model(X)
            loss = criterion(output, y)
            loss.backward()
            optimizer.step()
            train_loss += loss.item() * X.size(0)  # Accumulate the loss
        train_loss /= len(train_loader.dataset)  # Calculate the average loss
        train_loss_history.append(train_loss)

        # Validation step (optional, can be removed if not needed)
        with torch.no_grad():
            val_loss = 0.0
            for X, y in val_loader:
                X, y = X.to(device), y.to(device)
                output = model(X)
                val_loss += criterion(output, y).item() * X.size(0)
            val_loss /= len(val_loader.dataset)
            val_loss_history.append(val_loss)
            

    return train_loss_history, val_loss_history  # Return loss history for further analysis (optional)

def get_response(inp, model):
    with torch.no_grad():
        output = model(inp)
        _, predicted = torch.max(output.data, 1)
        if predicted.item() == 0:
            return 'Negative'
        else:
            return 'Positive'

def preprocess_user_input(prompt, vocab):
    # Preprocess the input (lowercase, remove special characters and numbers, tokenize)
    prompt = prompt.lower().replace('[^\w\s]', '').replace('\d', '')
    inp_data = torch.tensor(vocab(tokenizer(prompt)), dtype=torch.long)
    return inp_data

def main():
    print("Bot: Hello!")
