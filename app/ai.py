from textblob import TextBlob


def analyze_sentiment(text):

    analysis = TextBlob(text)

    polarity = analysis.sentiment.polarity

    if polarity > 0:
        return "Positive"

    elif polarity < 0:
        return "Negative"

    else:
        return "Neutral"


def summarize_text(text):

    sentences = text.split(".")

    if len(sentences) <= 2:
        return text

    summary = ".".join(sentences[:2])

    return summary + "."

def faq_answer(question):

    question = question.lower()

    if "password" in question or "reset" in question:
        return (
            "Click on the forgot password link "
            "and follow the instructions."
        )

    elif (
        "account" in question
        or "signup" in question
        or "register" in question
        or "sign up" in question
    ):
        return (
            "Click on Sign Up and fill in "
            "the registration form."
        )

    elif (
        "support" in question
        or "help" in question
        or "contact" in question
    ):
        return (
            "You can contact support through "
            "email or customer care."
        )

    else:
        return (
            "Sorry, I do not know the answer "
            "to that question."
        )