from stats import count_words, count_symbols, sort_dict
import sys

def get_book_text(path):
    with open(path) as f:
        text = f.read()
    return text


def main():
    if len(sys.argv) != 2:
        print ("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    text = get_book_text(path)
    num_words = count_words(text)
    #print(f"Found {num_words} total words")
    num_symbols = count_symbols(text)
    #print(num_symbols)
    sorted_num = sort_dict(num_symbols)

    print(f"""============ BOOKBOT ============
Analyzing book found at {path}...
----------- Word Count ----------
Found {num_words} total words
--------- Character Count -------""")
    for i in sorted_num:
        if i["char"].isalpha():
            print(f"{i["char"]}: {i["num"]}")
    print("""============= END ===============""")


main()