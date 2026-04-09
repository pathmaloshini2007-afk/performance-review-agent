def remove_bias(text):
    biased_words = ["lazy", "emotional", "aggressive"]

    for word in biased_words:
        text = text.replace(word, "")

    return text 
