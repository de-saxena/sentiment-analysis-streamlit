# 😊 Sentiment Analysis using NLP

A Machine Learning based Sentiment Analysis web application that predicts whether a given text expresses a **Positive** or **Negative** sentiment. The project leverages **Natural Language Processing (NLP)** techniques and a trained Machine Learning model, deployed through an interactive **Streamlit** interface.

---

## 📌 Features

- 😊 Predicts Positive or Negative sentiment
- ✍️ Accepts custom user text as input
- 🤖 Machine Learning based sentiment classification
- ⚡ Fast and interactive Streamlit web application
- 🧹 NLP text preprocessing
- 📊 Real-time sentiment prediction

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- NLTK
- TF-IDF Vectorizer
- Pickle

---

## 📂 Project Structure

```
sentiment-analysis-streamlit/
│
├── sentiment analysis/      # Source code
├── model.pkl                # Trained sentiment model
├── vectorizer.pkl           # TF-IDF vectorizer
├── requirements.txt         # Required libraries
├── README.md                # Project documentation
└── .gitignore
```

> **Note:** Rename your files for a cleaner repository:
>
> - `model(2).pkl` → `model.pkl`
> - `vectorizer(2).pkl` → `vectorizer.pkl`

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/de-saxena/sentiment-analysis-streamlit.git
```

### 2. Navigate to the project directory

```bash
cd sentiment-analysis-streamlit
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

---

## 📖 How It Works

1. Enter a sentence or review.
2. The text is preprocessed using NLP techniques.
3. The TF-IDF Vectorizer converts the text into numerical features.
4. The trained Machine Learning model predicts the sentiment.
5. The application displays whether the sentiment is **Positive** or **Negative**.

---

## 🧠 Machine Learning Workflow

- Data Collection
- Text Cleaning
- Tokenization
- Stopword Removal
- TF-IDF Vectorization
- Model Training
- Model Evaluation
- Sentiment Prediction

---

## 📊 Technologies Used

- Natural Language Processing (NLP)
- Machine Learning
- TF-IDF Vectorization
- Text Classification
- Data Preprocessing
- Streamlit

---

## 📸 Screenshots

Add screenshots of your application here.

Example:

```
Home Page

Prediction Result
```

---

## 🔮 Future Improvements

- Multi-class sentiment analysis
- Emotion detection
- Confidence score for predictions
- Batch sentiment analysis using CSV
- Deep Learning models (LSTM/BERT)
- Sentiment visualization dashboard
- Deploy on Streamlit Community Cloud

---

## 👨‍💻 Author

**Dev Saxena**

- GitHub: https://github.com/de-saxena

---

## ⭐ Support

If you found this project useful, please consider giving it a **Star ⭐** on GitHub.

---

## 📜 License

This project is licensed under the MIT License.
