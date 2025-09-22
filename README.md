# BPE TOKENIZER

A simple **Byte Pair Encoding (BPE) Tokenizer** implemented in Python. This project demonstrates subword tokenization, encoding text into integer tokens and convert them again into text ie decoding.

---


## ✨ Features

-Train on a text corpus(`alice.txt`) or any small dataset.
-Encode text into a sequence of integer tokens.
- Decode integer tokens back to text (lossless).
- Save and load tokenizer merges and vocabulary using JSON.
- Handles spaces with a special symbol (`▁`) for proper tokenization.



## 📂 File Structure
bpe_tokenizer/
│

├── src/

│ ├── tokenizer.py  # BPE tokenizer implementation

│ └── main.py  # Script to train, encode, decode, and save results

├── alice.txt  # Training corpus

├── output.txt  # Output for tokenization & detokenization

└── README.md  # This file

## 🚀 How to Use
1. **Clone or download the repository.**

2. **Open the project in VS Code** (or your preferred editor).  

3. **Install Python (>=3.8 recommended)** if not already installed.  

4. **Run the tokenizer:**

5. **Check Results in output.txt**

```bash

cd src
python main.py
