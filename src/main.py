from tokenizer import BPETokenizer
if __name__=="__main__":
    ### Load training data
    with open("alice.txt","r",encoding="utf-8") as f:
        text=f.read().lower()
        
    ###Training data
    tokenizer=BPETokenizer()
    tokenizer.train(text,num_merges=3)
    
    ###Encoding and Decoding
    sample="Alice was beginning to get very tired of sitting by her sister"
    sample = sample.replace(" ", "▁")
    encoded=tokenizer.encode(sample.lower())
    decoded=tokenizer.decode(encoded)
    
    
    ###Save result
    with open("output.txt","w",encoding="utf-8") as out:
        out.write("=== Alice Dataset ===\n\n")
        out.write("Sample text: "+sample+"\n\n")
        out.write("Encoded: "+str(encoded)+"\n\n")
        out.write("Decoded: "+decoded+"\n\n")
        
    print("\n")  
      
    # === Small Dataset Example ===
    small_text="She had peeped into the book her sister was reading, but it had no pictures or conversations in it."
    
    ###Initialising and training Tokenizer
    demo_tokenizer=BPETokenizer()
    demo_tokenizer.train(small_text,num_merges=8)
    
    ###Sample sentence to encode and decode
    sentence="the book had no pictures"
    sentence = sentence.replace(" ", "▁")
    sentence_encoded=demo_tokenizer.encode(sentence)
    sentence_decoded=demo_tokenizer.decode(sentence_encoded)
    
    with open("output.txt", "a", encoding="utf-8") as out:
        out.write("=== Small Dataset ===\n\n")
        out.write("Sample text: " + sentence + "\n\n")
        out.write("Encoded: " + str(sentence_encoded) + "\n\n")
        out.write("Decoded: " + sentence_decoded + "\n\n")
        
    print("\n")
    
    ###Demonstrating Through Diffrent Example
    tiny_text="There was nothing so VERY remarkable in that."
    
    ###Initialising and training Tokenizer
    dem_tokenizer=BPETokenizer()
    dem_tokenizer.train(tiny_text,num_merges=10)
    
    ###Sample sentence to encode and decode
    sample_sentence="nothing so remarkable"
    
    ###Tokenization
    sample_sentence = sample_sentence.replace(" ", "▁")
    encd=dem_tokenizer.encode(sample_sentence)
    
    ###DeTokenization
    decd=dem_tokenizer.decode(encd)
    
    with open("output.txt", "a", encoding="utf-8") as out:
        out.write("=== Demonstration of Tokenization and Detokenization ===\n\n")
        out.write("=== Tiny Dataset ===\n\n")
        out.write("Sample text: " + sample_sentence + "\n\n")
        out.write("Encoded: " + str(encd) + "\n\n")
        out.write("Decoded: " + decd + "\n\n")
    
    print("\n")

    print("Done ✅ Check output.txt")

        