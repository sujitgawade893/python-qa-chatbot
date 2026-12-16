# Python Q&A Chatbot

A simple personal chatbot that answers Python programming questions. You type a
question in plain English and it replies from a built-in knowledge base.

It runs in the terminal, works fully offline and needs no external libraries,
only Python 3.8 or newer.

## Example

```
You: difference between variable and constant

Bot: [Variable vs constant]
  - Variable: a name whose value can change while the program runs.
  - Constant: a value that should not change.
  ...
```

## Features

- Understands questions written in normal sentences, not just exact keywords
- Handles "difference between X and Y" questions, and says so honestly when it
  has no answer for that pair instead of guessing
- Replies to small talk (hi, thanks, great, bye)
- About 35 topics: variables, data types, lists, tuples, dictionaries, loops,
  functions, classes, exceptions, file handling, decorators, generators and more

## How to run

```bash
git clone https://github.com/sujitgawade893/python-qa-chatbot.git
cd python-qa-chatbot
python python_chatbot.py
```

Commands inside the chatbot:

- `help` shows some example questions
- `topics` lists everything the bot knows
- `quit` exits

## How it works

1. Every topic in the knowledge base has a name, some keywords and an answer.
2. The question is cleaned: lowercased, common words removed and each word
   reduced to a simple stem (so "lists" and "list" match).
3. The question is compared with every topic using TF-IDF and cosine similarity.
   Words that are rare across topics (like "decorator") count more than common ones.
4. The best match is returned if its score is above a threshold. Otherwise the bot
   says it doesn't know and suggests the closest topics.
5. For comparison questions, one topic has to cover both things being compared,
   otherwise the bot explains each one separately.

## Adding your own topics

Open `python_chatbot.py` and add an entry to the `knowledge` list:

```python
{
    "topic": "Your topic name",
    "keywords": "words people might use when asking about it",
    "answer": """
Your explanation here.

    print("code examples are indented by 4 spaces")
""",
},
```

## Possible improvements

- Load the knowledge base from a JSON file
- Smarter matching with sentence embeddings
- A simple GUI or web interface

## Author 
 Sujit Gawade
