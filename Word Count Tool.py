from collections import Counter
import string

def analyze_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

    
        num_lines = text.count("\n") + 1
        num_words = len(text.split())
        num_chars = len(text)

        
        translator = str.maketrans("", "", string.punctuation)
        cleaned_text = text.translate(translator).lower()
        words = cleaned_text.split()

        word_freq = Counter(words)

        # Display results
        print("\n📊 Text File Analysis 📊")
        print(f"Total Lines      : {num_lines}")
        print(f"Total Words      : {num_words}")
        print(f"Total Characters : {num_chars}")
        print("\n🔝 Top 10 Most Common Words:")
        for word, count in word_freq.most_common(10):
            print(f"{word} : {count}")

    except FileNotFoundError:
        print(f" Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f" Error: Permission denied for '{filename}'.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


if __name__ == "__main__":
    filename = "demo.txt"  
    analyze_file(filename)
