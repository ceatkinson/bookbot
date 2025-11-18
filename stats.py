def count_words(text):
    count = len(text.split())
    return count

def count_symbols(text):
    results = {}
    for i in text:
        i = str.lower(i)
        if i in results:
            results[i] += 1
        else:
            results[i] = 1
    return results

def sort_on(items):
    return items["num"]

def sort_dict(input):
    output = []
    for i in input:
        output.append({"char": i, "num": input[i]})
    output.sort(reverse=True, key=sort_on)
    return output

test = {'t': 29493, 'h': 19176, 'e': 44538, ' ': 70480}