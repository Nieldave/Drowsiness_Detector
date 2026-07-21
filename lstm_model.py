"""Sequence model that replaces the handcrafted fatigue score once you have
labeled data. Input: last N frames of [EAR, MAR, pitch, blink_flag].
Output: probability of fatigue (0-1)."""
import tensorflow as tf
from tensorflow.keras import layers, models


def build_lstm_model(sequence_length=60, num_features=4):
    model = models.Sequential([
        layers.Input(shape=(sequence_length, num_features)),
        layers.LSTM(32, return_sequences=True),
        layers.LSTM(16),
        layers.Dense(16, activation="relu"),
        layers.Dense(1, activation="sigmoid"),
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    return model