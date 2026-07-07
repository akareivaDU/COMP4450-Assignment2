import streamlit as st
import joblib


st.title("Movie Review Sentiment Analyzer")
st.write(
    "This app uses a Naive Bayes model trained on 50,000 IMDB movie "
    "reviews to predict whether a review is positive or negative. "
    "Type or paste a review below and click Analyze."
)


@st.cache_resource
def load_model():
    return joblib.load("model.pkl")


model = load_model()


user_text = st.text_area("Enter a movie review to analyze:", height=150)
analyze = st.button("Analyze")


if analyze:
    # Make sure the user actually entered some text first.
    if not user_text.strip():
        st.warning("Please enter a movie review before analyzing.")
    else:
        # The pipeline expects a list of documents, so wrap the text.
        prediction = model.predict([user_text])[0]
        probabilities = model.predict_proba([user_text])[0]

        # Map each class label to its probability for easy lookup.
        proba_by_class = dict(zip(model.classes_, probabilities))
        confidence = proba_by_class[prediction]

        st.subheader("Result")
        if prediction == "positive":
            st.success("Predicted Sentiment: Positive")
        else:
            st.error("Predicted Sentiment: Negative")

        st.write(f"**Confidence:** {confidence:.1%}")

        st.write("**Probability breakdown:**")
        for label in model.classes_:
            st.write(f"- {label.capitalize()}: {proba_by_class[label]:.1%}")
