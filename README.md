# Movie Review Sentiment Analyzer - Docker

COMP 4450 - Assignment 2

This project packages the sentiment analysis app from Assignment 1 into a Docker container. The model is a scikit-learn TF-IDF + Naive Bayes pipeline trained on the 50,000-review IMDB dataset, served through a Streamlit web app. The trained model (model.pkl) is included, so no retraining is needed.

## Prerequisites

- Docker installed and running
- make (pre-installed on macOS and Linux)

Python does not need to be installed. All dependencies are installed inside the container.

## How to Run

1. Clone this repository and move into the folder:

   git clone https://github.com/akareivaDU/COMP4450-Assignment2.git
   cd COMP4450-Assignment2

2. Build the Docker image:

   make build

3. Run the app:

   make run

4. Open http://localhost:8501 in your browser. Enter a movie review and click Analyze to see the predicted sentiment and confidence.

5. Stop the app with Ctrl+C, or run make stop from another terminal.

6. Remove the container and image:

   make clean
