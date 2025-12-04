import json
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# poem analyzer/ parser fuction
def analyze_poem(poem_text, output_fille="output/poem_data.json"):
    # Initialize sentiment analyzers
    analyzer = SentimentIntensityAnalyzer()
    lines = poem_text.strip().split('\n')
    data = []

    for line in lines:
        if not line.strip():
            continue # Skip empty lines
        # TextBlob sentiment analysis
        blob = TextBlob(line)
        polarity = blob.sentiment.polarity # Ranges from -1 (negative) to 1 (positive)
        intensity = abs(polarity) # Intensity as absolute value of polarity
        vader = analyzer.polarity_scores(line) ['compound'] # Ranges from -1 (negative) to 1 (positive)

        data.append({
            "line": line,
            "textblob_polarity": polarity,
            "vader_polarity": vader,
            "intensity": intensity,
            "length": len(line)
        })
        
    # Save to JSON file
    with open(output_fille, 'w') as f:
        json.dump(data, f, indent=4)

        print(f"Poem analysis saved to {output_fille}")

        # Example usage
if __name__ == "__main__":
    sample_poem = """\
    The woods are lovely, dark and deep,
    But I have promises to keep,
    And miles to go before I sleep,
    And miles to go before I sleep.
    """
    analyze_poem(sample_poem)