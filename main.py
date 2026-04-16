from transformers import pipeline

# Load sentiment analysis model
analyzer = pipeline("sentiment-analysis")

# Input text
text = input("Enter a text: ")

# Analyze
result = analyzer(text)

print("\nResult:")
print(result)