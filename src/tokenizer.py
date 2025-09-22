import collections
import json
class BPETokenizer:
    def __init__(self):
        self.vocab={}
        self.merges={}
        self.encoder={}
        self.decoder={}
    
    ###Counting Frequency Of Words
    def get_stats(self,vocab):
        pairs=collections.Counter()
        for word,freq in vocab.items():
            symbols=word.split()
            for i in range(len(symbols)-1):
                pairs[(symbols[i],symbols[i+1])]+=freq
        return pairs
    
    ###Merging The Most Frequent Pair Of Words
    def merge_vocab(self,pair,vocab):
        new_vocab={}
        bigram=" ".join(pair)
        replacement="".join(pair)
        for word,freq in vocab.items():
            new_word=word.replace(bigram,replacement)
            new_vocab[new_word]=freq
        return new_vocab
    
    
    
    ###Training Our Tokenizer
    def train(self,text,num_merges=100):
        text = text.replace(" ", "▁") ### replacing spaces with "_" (Added Extra)
        words=text.strip().split()
        vocab=collections.Counter([" ".join(w) for w in words])
        for i in range(num_merges):
            pairs=self.get_stats(vocab)
            if not pairs:
                break
            best=max(pairs,key=pairs.get)
            print(f"Merge {i+1}: {best}->freq {pairs[best]}") ### Step By Step Explanation Of Every Merge
            vocab=self.merge_vocab(best,vocab)
            self.merges[" ".join(best)]=i
        tokens=set()
        for word in vocab.keys():
            tokens.update(word.split())
        self.encoder={tok: i for i, tok in enumerate(tokens)}
        self.decoder={i: tok for tok, i in self.encoder.items()}
        self.vocab=vocab   
     
    ###Builiding Encoder And Decoder
    def encode(self, text):
    ###Encoding text into list of integers
    
        text = text.replace(" ", "▁")
        words = text.strip().split()
        tokens = []

        for w in words:
            chars = list(w)
            while True:
                pairs = [(chars[i], chars[i+1]) for i in range(len(chars)-1)]
                if not pairs:
                    break
                pair = min(pairs, key=lambda p: self.merges.get(" ".join(p), float("inf")))
                if " ".join(pair) not in self.merges:
                    break
                i = chars.index(pair[0])
                chars[i:i+2] = ["".join(pair)]
            tokens.extend([self.encoder[ch] for ch in chars if ch in self.encoder])
        return tokens
    
    def decode(self, ids):
        ###Decoding list of integers back into text.
        tokens = [self.decoder[i] for i in ids if i in self.decoder]
        text = "".join(tokens).replace("▁", " ")
        return text.strip()
    
    ### Some Extra Features Rather Than Just Encoding And Decoding
    ### After training saving all the merges and vocab to a JASON FILE which ensure reusablity of data
    ### Reduces Space Complexity
    
    def save(self, path="tokenizer.json"):
        ###Save merges and vocab to a JSON file.
        with open(path, "w", encoding="utf-8") as f:
            json.dump({
                "merges": self.merges,
                "encoder": self.encoder,
                "decoder": self.decoder
            }, f, ensure_ascii=False, indent=2)

    def load(self, path="tokenizer.json"):
        ###Load merges and vocab from JSON file.
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.merges = data["merges"]
        self.encoder = data["encoder"]
        self.decoder = data["decoder"]