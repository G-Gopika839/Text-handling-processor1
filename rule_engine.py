import string

positive_rules = {
    "win":2,
    "success":2,
    "award":2,
    "benefit":1,
    "growth":2,
    "improve":1,
    "popular":1,
    "celebrity":1
}

negative_rules = {
    "attack":-2,
    "war":-2,
    "crash":-2,
    "killed":-2,
    "defeat":-1,
    "assaulted":-2,
    "crime":-2,
    "conflict":-2,
    "tear":-1,
    "gas":-1
}

def analyze_text(chunk):

    text = " ".join(chunk).lower()

    words = [word.strip(string.punctuation) for word in text.split()]

    score = 0

    for word in words:

        if word in positive_rules:
            score += positive_rules[word]

        if word in negative_rules:
            score += negative_rules[word]

    if score > 0:
        sentiment = "Positive"
    elif score < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, score
def analyze_text(review):

    text = review.lower()

    words = [word.strip(string.punctuation) for word in text.split()]

    score = 0

    for word in words:

        if word in positive_rules:
            score += positive_rules[word]

        if word in negative_rules:
            score += negative_rules[word]

    if score > 0:
        sentiment = "Positive"
    elif score < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return review, sentiment, score