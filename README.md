# FakeNewsDetection: Computational Linguistics for Information Integrity

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![NLTK](https://img.shields.io/badge/Library-NLTK-blueviolet.svg)](https://www.nltk.org/)
[![Scikit-Learn](https://img.shields.io/badge/Framework-Scikit--Learn-orange.svg)](https://scikit-learn.org/)


## Executive Summary
**FakeNewsDetection** is an NLP-driven classification system designed to distinguish between factual reporting and misinformation. In an era of digital saturation, the proliferation of "fake news" poses a significant threat to social cohesion and informed decision-making. 

This project explores the lexical and structural differences in news corpora, utilizing machine learning to automate the identification of deceptive content through advanced text preprocessing and statistical modeling.

---

## Technical Pipeline

The system follows a rigorous NLP pipeline to transform unstructured text into a high-dimensional feature space.

### 1. Text Preprocessing & Normalization
To reduce noise and dimensionality, the following techniques are applied:
* **Tokenization**: Segmenting corpora into individual semantic units.
* **Stop-word Removal**: Eliminating high-frequency words (e.g., "the", "is") that carry minimal predictive value.
* **Stemming/Lemmatization**: Reducing words to their linguistic root (e.g., "running" $\to$ "run") to aggregate related tokens.
* **Regex Cleaning**: Removing URLs, special characters, and HTML tags to isolate the core narrative.

### 2. Feature Extraction (Vectorization)
The model converts text into numerical format using:
* **TF-IDF (Term Frequency-Inverse Document Frequency)**: A statistical measure used to evaluate how important a word is to a document in a collection. This helps penalize common words and highlight "signature" terms that characterize fake or real news.
* **N-grams**: Incorporating sequences of $n$ words to capture local context and stylistic phrasing (e.g., bi-grams and tri-grams).

### 3. Classification Models
The project benchmarks several supervised learning algorithms:
* **Passive Aggressive Classifier**: Optimized for large-scale data streams where the model is updated incrementally.
* **Naive Bayes**: Utilizing the Bayesian theorem with the "naive" assumption of conditional independence between features.
* **Logistic Regression**: Serving as a probabilistic baseline for binary classification.

---

## Evaluation Strategy

Given the societal impact of misinformation, the model is evaluated beyond simple accuracy:
* **Precision**: The ability of the classifier not to label a real news story as fake (minimizing "Censorship").
* **Recall**: The ability of the classifier to find all the fake news instances (minimizing "Misinformation spread").
* **F1-Score**: The balance between Precision and Recall, critical for a robust detection system.

---

## Getting Started

### Prerequisites
* Python 3.9+
* Scikit-learn, NLTK, Pandas

### Installation
git clone [https://github.com/AKDev32/FakeNewsDetection.git](https://github.com/AKDev32/FakeNewsDetection.git)
cd FakeNewsDetection
pip install -r requirements.txt


---

## Educational Objectives

Through the systematic development of this detection pipeline, I have conducted empirical investigations into:

* **Lexical & Stylometric Analysis**: Identifying the specific linguistic markers—such as sensationalist syntax and high-emotionality tokens—that statistically correlate with deceptive narratives.
* **Vector Space Modeling**: Understanding the mathematical mapping of documents into high-dimensional space via **TF-IDF**, and analyzing the subsequent "Curse of Dimensionality" on model convergence.
* **Cross-Domain Generalization**: Assessing the robustness of the classifier when trained on specific corpora (e.g., political news) and evaluated against disparate domains (e.g., public health or emerging technology).

---

## Future Work

To evolve the system toward a more holistic misinformation defense suite, the following roadmap is proposed:

1.  **Affective Computing & Sentiment Integration**: Incorporating the "Emotional Tone" of an article as a primary feature, specifically focusing on high-arousal emotions (e.g., anger or fear) often leveraged by misinformation campaigns.
2.  **Transformer-based Architectures**: Transitioning from statistical vectorization (TF-IDF) to deep contextual embeddings using **BERT** (*Bidirectional Encoder Representations from Transformers*) to capture long-range semantic dependencies.
3.  **Real-Time Inference Interface**: Developing a live web-scraping bridge or browser extension to run real-time inference on active news headlines and social media streams.

---

**Author:** [Aman Kumar / AKDev32]  
**Academic Focus:** Computational Linguistics / Machine Learning
