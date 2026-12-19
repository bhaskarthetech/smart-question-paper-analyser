
Smart Question Paper Analyser

## 🚀 Live Demo
Try the application here:
https://xfwdv3nu8ddkkga.streamlit.app/

## 📂 Source Code
GitHub Repository:
https://github.com/bhaskarthetech/smart-question-paper-analyser

An ML-based project that extracts questions from PDF documents and classifies them according to Bloom's Taxonomy. It is designed to support engineering question-paper analysis and academic assessment.

Project Overview

The project explores how Natural Language Processing and Machine Learning can help classify academic questions into three Bloom's Taxonomy levels:

- Understand
- Apply
- Analyse

It also organizes assignment questions according to their subject and syllabus unit.

Features

- PDF text extraction using PyMuPDF.
- Automatic extraction of numbered questions.
- Bloom's Taxonomy classification.
- TF-IDF text feature extraction.
- Logistic Regression baseline classifier.
- Classification report and confusion matrix.
- CSV export of extracted questions and predictions.
- Dataset distribution analysis by subject, unit and Bloom level.

Dataset

The current dataset contains 115 assignment questions:

Subject| Questions
Data Structure and Complexity| 75
Operating System & Security| 40
Total| 115

The questions are sourced from academic assignments, not 200 publicly collected previous-year examination questions.

Bloom's Taxonomy and unit labels are provisional and have not yet been independently verified.

Technology Stack

- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorizer
- Logistic Regression
- PyMuPDF
- Joblib
- Google Colab

Machine Learning Methodology

1. Collect and organize assignment questions.
2. Preprocess question text.
3. Convert text into numerical features using TF-IDF.
4. Train a Logistic Regression classifier.
5. Evaluate predictions using accuracy, precision, recall, F1-score and a confusion matrix.
6. Save the trained model for reuse.

Baseline Model Results

Model: TF-IDF + Logistic Regression

Test accuracy: 52.17%

Test samples: 23

Bloom Level| F1-score
Analyse| 0.40
Apply| 0.31
Understand| 0.64

These are preliminary results from a small dataset with provisional labels. They should not be interpreted as validated real-world performance.

PDF Analysis Demonstration

A 40-question Operating System assignment PDF was processed.

Predicted distribution:

Bloom Level| Questions
Understand| 26
Apply| 7
Analyse| 7

The demonstration PDF overlaps with the assignment material used to build the dataset. Therefore, this is a functional demonstration, not an independent evaluation.

Project Artifacts

- "project_backup.zip": Dataset, trained model, evaluation report and PDF analysis output.
- "data/assignment_questions.csv": Combined assignment dataset.
- "models/bloom_baseline.pkl": Trained baseline model.
- "evaluation/baseline_results.json": Evaluation metrics.
- "outputs/pdf_analysis.csv": PDF extraction and prediction results.

Limitations

- Current dataset has 115 assignment questions, not 200 public examination-paper questions.
- Bloom's Taxonomy labels are provisional.
- Baseline accuracy is based on a small test set.
- No LLM comparison or fine-tuning has been implemented yet.
- Marks-based analysis is not available because marks data is missing.
- PDF extraction currently focuses on numbered questions.

Future Improvements

- Collect and verify at least 200 questions from public examination papers.
- Manually validate Bloom's Taxonomy labels.
- Add syllabus-based unit coverage analysis.
- Compare the baseline model with an LLM-based classifier.
- Improve PDF parsing for scanned documents.
- Add marks-weightage analysis.
- Build an interactive dashboard.

Author

Umesh Kumar 

B.Tech Student | Artificial Intelligence and Machine Learning

GitHub: https://github.com/bhaskarthetech

---

This project is an academic ML prototype developed to explore automated question-paper analysis using NLP and Machine Learning.
