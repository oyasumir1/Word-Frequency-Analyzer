import string


def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None


def clean_text(text):
    text = text.lower()
    for ch in string.punctuation:
        text = text.replace(ch, "")
    return text


def get_words(text):
    return clean_text(text).split()


def count_words(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def unique_words(words):
    return set(words)


def top_words(counts, n=10):
    items = list(counts.items())
    items.sort(key=lambda pair: (-pair[1], pair[0]))
    return items[:n]


def longest_word(words):
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest


def analyze(text, n=10):
    words = get_words(text)
    counts = count_words(words)
    return {
        "total": len(words),
        "unique": len(unique_words(words)),
        "top": top_words(counts, n),
        "longest": longest_word(words),
    }


def print_report(result):
    print("=== Word Frequency Report ===")
    print("Total words :", result["total"])
    print("Unique words:", result["unique"])
    print("Longest word:", result["longest"])
    print("\nTop words:")
    for word, count in result["top"]:
        print(f"  {word:<15} {count}")


def ask_for_file():
    
    while True:
        filename = input("Enter file name (e.g. data1.txt), or 'q' to quit: ").strip()

        if filename.lower() == "q":
            return None, None

        text = read_file(filename)
        if text is None:
            print(f"Error: could not find '{filename}'. Check the name and make sure it is in the same folder.\n")
        else:
            return filename, text


def main():
    filename, text = ask_for_file()

    if filename is None:
        print("Program terminated.")
        return

    if text.strip() == "":
        print(f"'{filename}' is empty. Nothing to analyze.")
        return

    print_report(analyze(text))


if __name__ == "__main__":
    main()