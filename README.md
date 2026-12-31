# Support Router

A confidence-aware NLP system for customer support intent classification
and human handoff.

## Overview

This project aims to classify customer support messages into 150 intents
and automatically route high-confidence predictions while forwarding
uncertain and unsupported requests to human agents.

## Objectives

- Fine-tune DistilBERT for intent classification.
- Compare against a prompted Qwen2.5-1.5B-Instruct baseline.
- Implement TF-IDF with Logistic Regression as a traditional ML baseline.
- Evaluate confidence-based human handoff strategies.
- Maximize automation coverage while maintaining at least 95% accuracy
  on automatically routed requests.

## Dataset

CLINC150 — An intent classification dataset containing 150 intents
across 10 domains, including out-of-scope examples.

- [Dataset Paper](https://aclanthology.org/D19-1131/)
- [Official Repository](https://github.com/clinc/oos-eval)

## Planned Models

- TF-IDF + Logistic Regression
- DistilBERT
- Qwen2.5-1.5B-Instruct

## Planned Handoff Strategies

- Maximum Softmax Probability
- Energy Score
- Explicit Out-of-Scope Classification

## Tech Stack

- Python
- PyTorch
- Hugging Face Transformers
- Scikit-learn
- Pandas
- Gradio
- Jupyter Notebook

## Project Status

In development.