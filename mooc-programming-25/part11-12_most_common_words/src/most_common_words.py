# WRITE YOUR SOLUTION HERE:
def most_common_words(filename: str, lower_limit: int):
    word_freq = {}
    with open(filename, 'r') as file:
        words = file.read().replace(',','').replace('.','').strip().split()
        for word in words:
            if word in word_freq:
                word_freq[word]+=1
            else:
                word_freq[word]=1
  
    return {key : word_freq[key] for key in word_freq if word_freq[key] >= lower_limit}

if __name__ == "__main__":
    print(most_common_words("comprehensions.txt", 3))

