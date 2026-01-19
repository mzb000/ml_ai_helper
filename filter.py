"""
Domain filter for the ML/AI Learning Assistant.
Ensures conversations stay focused on Data Science, Machine Learning, and AI topics.
"""

# Comprehensive list of allowed topics and keywords
ALLOWED_TOPICS = [
    # Core Topics
    "machine learning", "ml", "deep learning", "ai", "artificial intelligence",
    "data science", "data analysis", "data analytics", "statistics", "probability",
    
    # Algorithms & Techniques
    "neural network", "cnn", "rnn", "lstm", "transformer", "attention mechanism",
    "regression", "linear regression", "logistic regression", "polynomial regression",
    "classification", "clustering", "k-means", "dbscan", "hierarchical clustering",
    "decision tree", "random forest", "gradient boosting", "xgboost", "lightgbm",
    "svm", "support vector machine", "naive bayes", "knn", "k-nearest neighbor",
    "pca", "dimensionality reduction", "feature selection", "feature engineering",
    "ensemble learning", "bagging", "boosting", "stacking",
    "reinforcement learning", "q-learning", "deep q-network", "policy gradient",
    
    # Deep Learning Specifics
    "convolutional", "recurrent", "autoencoder", "gan", "generative adversarial network",
    "backpropagation", "gradient descent", "adam", "sgd", "optimizer",
    "activation function", "relu", "sigmoid", "tanh", "softmax",
    "batch normalization", "dropout", "regularization", "overfitting", "underfitting",
    
    # Python & Libraries
    "python", "numpy", "pandas", "matplotlib", "seaborn", "plotly",
    "scikit-learn", "sklearn", "tensorflow", "keras", "pytorch",
    "scipy", "statsmodels", "jupyter", "notebook", "colab",
    
    # Math & Statistics
    "linear algebra", "matrix", "vector", "calculus", "derivative", "integral",
    "mean", "median", "standard deviation", "variance", "correlation",
    "distribution", "normal distribution", "gaussian", "binomial", "poisson",
    "hypothesis testing", "p-value", "confidence interval", "anova",
    "bayesian", "frequentist",
    
    # Model Evaluation
    "accuracy", "precision", "recall", "f1 score", "roc", "auc", "confusion matrix",
    "cross validation", "train test split", "validation set",
    "bias variance tradeoff", "mse", "mae", "rmse", "r-squared",
    
    # Data Processing
    "data cleaning", "missing data", "imputation", "outlier", "normalization",
    "standardization", "encoding", "one-hot encoding", "label encoding",
    "data augmentation", "feature scaling", "train test split",
    
    # NLP (Natural Language Processing)
    "nlp", "natural language processing", "tokenization", "word embedding",
    "word2vec", "glove", "bert", "gpt", "sentiment analysis", "text classification",
    
    # Computer Vision
    "computer vision", "image classification", "object detection", "image segmentation",
    "yolo", "resnet", "vgg", "inception",
    
    # Time Series
    "time series", "arima", "forecasting", "seasonal decomposition",
    
    # ML Operations
    "model deployment", "mlops", "model serving", "hyperparameter tuning",
    "grid search", "random search", "pipeline", "model evaluation",
]

# Common off-topic queries that should be redirected
OFF_TOPIC_KEYWORDS = [
    "weather", "news", "sports", "celebrities", "entertainment",
    "cooking", "recipe", "restaurant", "travel", "vacation",
    "politics", "current events", "stock market", "finance",
]


def is_relevant_topic(query: str) -> tuple[bool, str]:
    """
    Check if a user query is relevant to AI/ML/Data Science topics.
    
    Args:
        query: User's input message
        
    Returns:
        tuple: (is_relevant: bool, message: str)
            - is_relevant: True if query is on-topic, False otherwise
            - message: Empty string if relevant, helpful redirect message if not
    """
    query_lower = query.lower()
    
    # Check if query contains any allowed topic keywords
    for topic in ALLOWED_TOPICS:
        if topic in query_lower:
            return True, ""
    
    # Check for common off-topic keywords
    for keyword in OFF_TOPIC_KEYWORDS:
        if keyword in query_lower:
            return False, get_redirect_message()
    
    # Additional heuristics
    # If query mentions code/programming concepts, likely relevant
    code_indicators = ["code", "program", "function", "class", "variable", "algorithm", "implement"]
    if any(indicator in query_lower for indicator in code_indicators):
        # Still check if it's in ML/AI context
        if len(query.split()) > 3:  # Longer queries are more likely to be contextual
            return True, ""
    
    # If very short query (1-2 words), be lenient and allow
    if len(query.split()) <= 2:
        return True, ""
    
    # Default: If we can't determine clearly, give benefit of doubt but with a gentle note
    if len(query.split()) > 10:  # Long queries that don't match keywords
        return False, get_redirect_message()
    
    return True, ""


def get_redirect_message() -> str:
    """
    Returns a friendly message to redirect users back to AI/ML topics.
    """
    messages = [
        "I'm specialized in helping you learn AI, Machine Learning, and Data Science! Could you ask me something about these topics instead?",
        "I'm your AI/ML tutor! I'm best at helping with topics like machine learning algorithms, data science, Python programming, statistics, and neural networks. What would you like to learn about?",
        "Let's focus on AI and Machine Learning topics! I can help you with algorithms, Python data science libraries, deep learning, statistics, and more. What are you curious about?",
    ]
    
    # Return the first message (you could randomize this if desired)
    return messages[0]


def filter_message(user_message: str) -> tuple[bool, str]:
    """
    Main filtering function to be used by the Flask app.
    
    Args:
        user_message: The message from the user
        
    Returns:
        tuple: (should_process: bool, response_or_empty: str)
            - should_process: True if message should be sent to AI, False if filtered
            - response_or_empty: Empty if should_process=True, redirect message if False
    """
    is_relevant, redirect_msg = is_relevant_topic(user_message)
    
    if is_relevant:
        return True, ""
    else:
        return False, redirect_msg
