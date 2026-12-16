# Python Q&A chatbot
# Answers basic python questions from a small knowledge base (works offline).

import math
import random
import re
from collections import Counter

# each entry has a topic name, keywords people might use, and the answer
knowledge = [
    {
        "topic": "What is Python?",
        "keywords": "python language introduction what is about interpreted high-level general purpose",
        "answer": """
Python is a high-level, interpreted, general-purpose programming language
known for its easy-to-read syntax. It is used for web development, data
science, automation, AI and a lot more.
""",
    },
    {
        "topic": "Variables",
        "keywords": "variable variables declare assign assignment name value store",
        "answer": """
A variable is just a name that refers to a value. No type declaration needed.

    age = 25
    name = "Asha"
    price = 9.99

Python is dynamically typed so the same variable can hold a different type later.
""",
    },
    {
        "topic": "Data types",
        "keywords": "data types datatype int float str bool none built-in basic type",
        "answer": """
Common built-in types:
  - int (5), float (3.14), complex (2+3j)
  - str ("hi"), bool (True/False), None
  - list, tuple, dict, set

Use type(x) to check the type of a value.
""",
    },
    {
        "topic": "Type conversion (casting)",
        "keywords": "convert conversion casting cast int str float change type string to integer",
        "answer": """
Use the type name as a function:

    int("42")      # 42
    float("3.5")   # 3.5
    str(100)       # '100'
    list("abc")    # ['a', 'b', 'c']

int("abc") will give a ValueError.
""",
    },
    {
        "topic": "Print and input",
        "keywords": "print input output read user console keyboard display show",
        "answer": """
    name = input("Your name: ")    # input always returns a string
    print("Hello,", name)
    print(f"Hello, {name}!")       # f-string
""",
    },
    {
        "topic": "Strings",
        "keywords": "string strings str text format fstring f-string upper lower split join replace strip",
        "answer": """
Strings are immutable (you can't change them in place).

    s = "Hello World"
    s.upper()                 # 'HELLO WORLD'
    s.split()                 # ['Hello', 'World']
    " ".join(["a", "b"])      # 'a b'
    s.replace("World", "Python")
    len(s)
""",
    },
    {
        "topic": "Lists",
        "keywords": "list lists append remove pop insert sort index mutable sequence",
        "answer": """
A list is an ordered collection that you can change.

    nums = [3, 1, 2]
    nums.append(4)       # add at the end
    nums.insert(0, 9)    # add at an index
    nums.remove(1)       # remove by value
    nums.pop()           # remove the last item
    nums.sort()          # sort the list
    len(nums)
""",
    },
    {
        "topic": "Tuples",
        "keywords": "tuple tuples immutable unpack unpacking fixed",
        "answer": """
A tuple is like a list but it cannot be changed after creating it.

    point = (3, 4)
    x, y = point      # unpacking

Good for fixed data. Tuples can also be used as dictionary keys.
""",
    },
    {
        "topic": "Dictionaries",
        "keywords": "dictionary dictionaries dict key value pair mapping hash map get keys values items",
        "answer": """
A dictionary stores data as key-value pairs.

    user = {"name": "Ravi", "age": 30}
    user["name"]               # 'Ravi'
    user.get("city", "N/A")    # safe way, gives default if key is missing
    user["city"] = "Pune"      # add or update
    for k, v in user.items():
        print(k, v)
""",
    },
    {
        "topic": "Sets",
        "keywords": "set sets unique duplicate union intersection difference unordered",
        "answer": """
A set is an unordered collection with no duplicates.

    a = {1, 2, 3}
    b = {3, 4}
    a | b    # union        {1, 2, 3, 4}
    a & b    # intersection {3}
    a - b    # difference   {1, 2}

Easy way to remove duplicates from a list: list(set(items))
""",
    },
    {
        "topic": "List vs tuple",
        "keywords": "list tuple mutable immutable",
        "answer": """
  - List: can be changed, written with [ ], has more methods.
  - Tuple: cannot be changed, written with ( ), a bit faster, can be used
    as a dictionary key.

Use a list when data changes, a tuple when it should stay fixed.
""",
    },
    {
        "topic": "Mutable vs immutable",
        "keywords": "mutable immutable change modify objects",
        "answer": """
Mutable objects can be changed after they are created (list, dict, set).
Immutable objects cannot (int, float, str, tuple, bool).
When you "change" an immutable value, Python actually makes a new object.
""",
    },
    {
        "topic": "If / elif / else",
        "keywords": "if else elif condition conditional statement decision branch",
        "answer": """
    score = 72
    if score >= 90:
        print("A")
    elif score >= 60:
        print("B")
    else:
        print("C")

Indentation decides which lines belong to the block.
""",
    },
    {
        "topic": "For loops",
        "keywords": "for loop loops iterate iteration range enumerate repeat",
        "answer": """
    for i in range(3):        # 0, 1, 2
        print(i)

    for index, ch in enumerate("abc"):
        print(index, ch)

break stops the loop, continue skips to the next round.
""",
    },
    {
        "topic": "While loops",
        "keywords": "while loop loops condition repeat infinite break continue",
        "answer": """
    n = 3
    while n > 0:
        print(n)
        n -= 1

A while loop keeps running as long as the condition is True. Make sure the
condition becomes False at some point, otherwise it runs forever.
""",
    },
    {
        "topic": "Functions",
        "keywords": "function functions def define call return parameter argument default",
        "answer": """
    def greet(name, greeting="Hello"):
        return f"{greeting}, {name}!"

    greet("Asha")          # 'Hello, Asha!'
    greet("Asha", "Hi")    # 'Hi, Asha!'

def creates the function and return sends a value back.
""",
    },
    {
        "topic": "*args and **kwargs",
        "keywords": "args kwargs variable arguments positional keyword arbitrary number star",
        "answer": """
    def demo(*args, **kwargs):
        print(args)      # tuple of extra positional arguments
        print(kwargs)    # dictionary of extra keyword arguments

    demo(1, 2, x=10, y=20)
""",
    },
    {
        "topic": "Lambda functions",
        "keywords": "lambda anonymous function inline small one-line",
        "answer": """
A lambda is a small one-line function without a name.

    square = lambda x: x * x
    square(5)    # 25

    sorted(words, key=lambda w: len(w))
""",
    },
    {
        "topic": "List comprehension",
        "keywords": "list comprehension comprehensions shortcut concise create build filter",
        "answer": """
A short way to build a list in one line.

    squares = [x * x for x in range(5)]               # [0, 1, 4, 9, 16]
    evens = [x for x in range(10) if x % 2 == 0]      # [0, 2, 4, 6, 8]
""",
    },
    {
        "topic": "Slicing",
        "keywords": "slice slicing substring sublist range index negative reverse step",
        "answer": """
Format is  sequence[start:stop:step]  (stop is not included)

    s = "abcdef"
    s[1:4]     # 'bcd'
    s[:3]      # 'abc'
    s[-2:]     # 'ef'
    s[::-1]    # 'fedcba'  (reverses it)
""",
    },
    {
        "topic": "Classes and objects (OOP)",
        "keywords": "class classes object objects oop object-oriented init self constructor method attribute instance",
        "answer": """
    class Dog:
        def __init__(self, name):     # constructor
            self.name = name

        def bark(self):
            return self.name + " says woof!"

    d = Dog("Tommy")
    d.bark()

self means the current object. __init__ runs automatically when you create an object.
""",
    },
    {
        "topic": "Inheritance",
        "keywords": "inheritance inherit subclass parent child super override base derived",
        "answer": """
    class Animal:
        def speak(self):
            return "..."

    class Cat(Animal):        # Cat inherits from Animal
        def speak(self):      # overriding the parent method
            return "Meow"

Use super() if you want to call the parent class's method.
""",
    },
    {
        "topic": "Exception handling",
        "keywords": "exception exceptions error errors try except finally raise handle handling catch",
        "answer": """
    try:
        x = int(input("Number: "))
        print(10 / x)
    except ValueError:
        print("Not a number")
    except ZeroDivisionError:
        print("Can't divide by zero")
    finally:
        print("This always runs")

Use raise if you want to throw an error yourself.
""",
    },
    {
        "topic": "File handling",
        "keywords": "file files read write open close append text csv with statement context manager",
        "answer": """
    with open("notes.txt", "w") as f:     # "w" write, "a" append, "r" read
        f.write("Hello\\n")

    with open("notes.txt") as f:
        for line in f:
            print(line.strip())

Using "with" closes the file automatically.
""",
    },
    {
        "topic": "Modules and imports",
        "keywords": "module modules import library libraries package packages from math random standard",
        "answer": """
    import math
    from random import randint
    import numpy as np

    math.sqrt(16)

A module is a .py file and a package is a folder of modules.
""",
    },
    {
        "topic": "pip and virtual environments",
        "keywords": "pip install package virtual environment venv requirements dependencies",
        "answer": """
    pip install requests               # install a package
    pip freeze > requirements.txt      # save installed packages
    pip install -r requirements.txt    # install them again somewhere else

To make a virtual environment:
    python -m venv venv
    source venv/bin/activate           # on Windows: venv\\Scripts\\activate
""",
    },
    {
        "topic": "Decorators",
        "keywords": "decorator decorators wrapper @ modify function behavior",
        "answer": """
A decorator adds extra behaviour to a function without changing its code.

    def log(func):
        def wrapper(*args, **kwargs):
            print("Calling", func.__name__)
            return func(*args, **kwargs)
        return wrapper

    @log
    def hello():
        print("Hi")
""",
    },
    {
        "topic": "Generators",
        "keywords": "generator generators yield lazy iterator iterators memory",
        "answer": """
Generators give values one at a time using yield, so they save memory.

    def count_up(n):
        for i in range(n):
            yield i

    for x in count_up(3):
        print(x)
""",
    },
    {
        "topic": "is vs ==",
        "keywords": "is == equals double equal identity equality compare difference operator",
        "answer": """
  - ==  checks if two values are equal.
  - is  checks if both names point to the same object in memory.

    a = [1, 2]
    b = [1, 2]
    a == b    # True
    a is b    # False

Mostly 'is' is used with None:  if x is None
""",
    },
    {
        "topic": "Recursion",
        "keywords": "recursion recursive function calls itself base case factorial",
        "answer": """
Recursion is when a function calls itself. It always needs a base case to stop.

    def factorial(n):
        if n <= 1:
            return 1
        return n * factorial(n - 1)
""",
    },
    {
        "topic": "Sorting",
        "keywords": "sort sorted sorting order ascending descending reverse key",
        "answer": """
    nums = [3, 1, 2]
    nums.sort()                     # changes the original list
    sorted(nums, reverse=True)      # gives a new sorted list
    sorted(words, key=len)          # sort by length
""",
    },
    {
        "topic": "map, filter, zip",
        "keywords": "map filter zip reduce functional higher-order combine",
        "answer": """
    list(map(str.upper, ["a", "b"]))            # ['A', 'B']
    list(filter(lambda x: x > 1, [1, 2, 3]))    # [2, 3]
    list(zip([1, 2], ["a", "b"]))               # [(1, 'a'), (2, 'b')]
""",
    },
    {
        "topic": "Variable vs constant",
        "keywords": "variable constant constants uppercase fixed unchanged final",
        "answer": """
  - Variable: a name whose value can change while the program runs.
  - Constant: a value that should not change.

Python doesn't have real constants. People just write them in UPPER_CASE
and agree not to change them.

    count = 5        # variable
    count = 6        # fine
    PI = 3.14159     # constant (only by convention)
""",
    },
    {
        "topic": "Function vs method",
        "keywords": "function method methods class object self dot call",
        "answer": """
  - Function: a standalone block of code made with def, called by its name, e.g. len(x)
  - Method: a function that belongs to a class/object, called with a dot,
    e.g. x.append(1). Its first parameter is usually self.
""",
    },
    {
        "topic": "List vs dictionary",
        "keywords": "list dictionary dict index key lookup ordered",
        "answer": """
  - List: items are accessed by position, my_list[0]
  - Dictionary: items are accessed by key, my_dict["name"], and lookup is fast

Use a list for a plain sequence of items and a dictionary when each value has a label.
""",
    },
    {
        "topic": "break, continue and pass",
        "keywords": "break continue pass loop skip exit stop statement placeholder",
        "answer": """
  - break: leave the loop immediately
  - continue: skip the rest of this round and go to the next one
  - pass: does nothing, used as a placeholder

    for i in range(5):
        if i == 2:
            continue
        if i == 4:
            break
        print(i)      # prints 0, 1, 3
""",
    },
    {
        "topic": "List vs array",
        "keywords": "list array arrays numpy array module homogeneous numeric",
        "answer": """
  - List: built in, can hold different types together.
  - Array (array module or NumPy): holds only one type, uses less memory and
    is much faster for numbers.

Lists for general use, NumPy arrays for maths and big numeric data.
""",
    },
    {
        "topic": "PEP 8 / coding style",
        "keywords": "pep8 pep style guide naming convention snake case formatting indentation",
        "answer": """
PEP 8 is the official style guide for Python code:
  - 4 spaces for indentation
  - snake_case for variables and functions, CamelCase for classes
  - lines up to about 79 characters
  - two blank lines between functions/classes
""",
    },
]

# words that don't help in finding the right topic
stop_words = {
    "a", "an", "the", "is", "are", "was", "were", "be", "to", "of", "in", "on",
    "for", "with", "and", "or", "it", "this", "that", "do", "does", "did", "can",
    "i", "me", "my", "you", "your", "how", "what", "why", "when", "which", "tell",
    "explain", "please", "about", "use", "using", "used", "work", "works", "mean",
    "means", "give", "show", "example", "examples", "write", "make", "get",
}

# words that only say "this is a comparison", not what is being compared
compare_words = {
    "difference", "differences", "different", "differ", "between", "versus",
    "vs", "compare", "comparison", "contrast", "distinguish", "or",
}

# these appear in almost every question so ignore them when searching
common_words = {"python", "py", "programming", "code", "language"}

threshold = 0.10   # minimum score to accept an answer


def stem(word):
    # very basic: lists -> list, looping -> loop, tuples -> tuple
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if word.endswith("ss") or len(word) <= 3:
        return word
    if word.endswith(("sses", "xes", "ches", "shes", "zes")):
        return word[:-2]
    if word.endswith("s"):
        return word[:-1]
    for suffix in ("ing", "ed"):
        if len(word) > len(suffix) + 2 and word.endswith(suffix):
            word = word[:-len(suffix)]
            if len(word) > 3 and word[-1] == word[-2]:
                word = word[:-1]
            break
    return word


def tokenize(text):
    words = re.findall(r"[a-z0-9_@*+=.\-]+", text.lower())
    tokens = []
    for w in words:
        w = w.strip(".")
        if w in ("", "-", "+", "*", "=", "@"):
            continue
        if w in stop_words or w in compare_words:
            continue
        tokens.append(stem(w))
    return tokens


def question_tokens(question):
    tokens = tokenize(question)
    cleaned = [t for t in tokens if t not in common_words]
    # if nothing is left (like "what is python?") use the original tokens
    return cleaned or tokens


def is_comparison(question):
    words = set(re.findall(r"[a-z.]+", question.lower()))
    return bool(words & (compare_words - {"or"}))


# build the search index once when the program starts
docs = []
for entry in knowledge:
    # topic is repeated so it counts more than the other keywords
    docs.append(tokenize((entry["topic"] + " ") * 3 + entry["keywords"]))

doc_sets = [set(d) for d in docs]

doc_count = Counter()
for d in docs:
    for word in set(d):
        doc_count[word] += 1

idf = {}
for word, count in doc_count.items():
    idf[word] = math.log((len(docs) + 1) / (count + 1)) + 1


def make_vector(tokens):
    counts = Counter(tokens)
    vec = {}
    for word, c in counts.items():
        vec[word] = c * idf.get(word, 1.0)
    length = math.sqrt(sum(v * v for v in vec.values())) or 1.0
    return {word: v / length for word, v in vec.items()}


doc_vectors = [make_vector(d) for d in docs]


def search(question, top_k=3):
    # returns a list of (score, index of entry), best first
    q_vec = make_vector(question_tokens(question))
    scores = []
    for i, d_vec in enumerate(doc_vectors):
        score = 0
        for word, weight in q_vec.items():
            score += weight * d_vec.get(word, 0)
        scores.append((score, i))
    scores.sort(reverse=True)
    return scores[:top_k]


# small talk: (pattern for the whole message, possible replies)
small_talk_list = [
    (r"(hi|hii+|hello|hey+|hola|namaste|yo|sup|good (morning|afternoon|evening))( there| buddy| bot)?",
     ["Hello! I'm your Python helper. Ask me a Python question (type 'help' for tips).",
      "Hey there! What would you like to learn about Python today?"]),
    (r"(thanks|thank you|thank u|thx|ty|thanks a lot|thank you so much|thanks a ton|many thanks|thank you very much)( buddy| bot)?",
     ["You're welcome! Ask me anything else about Python anytime.",
      "Happy to help! Got another Python question?",
      "Anytime! Feel free to ask more."]),
    (r"(great|nice|awesome|cool|perfect|good|excellent|amazing|wonderful|super|fantastic|"
     r"great job|good job|nice one|well done|got it|understood|i see|makes sense|that helps|helpful|"
     r"that was helpful|very helpful|love it|brilliant)( buddy| bot)?",
     ["Glad that helped! Want to try another Python topic?",
      "Awesome! Ask me another question whenever you're ready.",
      "Great! Type 'topics' if you'd like to see what else I can explain."]),
    (r"(ok|okay|k|alright|fine|sure|hmm+|oh|ohh|yes|yeah|yep|no|nope|nothing)",
     ["Okay! Let me know if you have a Python question.",
      "Sure! I'm here whenever you want to ask something."]),
    (r"(how are you|how r u|how are you doing|how do you do|whats up|what s up|hows it going)( today)?",
     ["I'm doing great, thanks for asking! Ready to answer your Python questions.",
      "All good here! What Python topic shall we look at?"]),
    (r"(who are you|what are you|what is your name|whats your name|what s your name|tell me about yourself|introduce yourself)",
     ["I'm a personal Python Q&A chatbot. I answer Python questions from my built-in knowledge base. Type 'topics' to see what I know."]),
    (r"(what can you do|what do you do|how can you help( me)?)",
     ["I can answer questions about Python like variables, lists, loops, functions, OOP, "
      "exceptions, files and more. Type 'topics' for the full list."]),
    (r"(sorry|my bad|oops)",
     ["No problem at all! Go ahead and ask your question."]),
    (r"(good ?night|see you|see ya|take care|cya|good bye|goodbye|bye bye)",
     ["Goodbye! Happy coding! (Type 'quit' to close me.)"]),
]


def small_talk(text):
    cleaned = re.sub(r"[^a-z0-9 ]+", " ", text.lower())
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    for pattern, replies in small_talk_list:
        if re.fullmatch(pattern, cleaned):
            return random.choice(replies)
    return None


def show_topics():
    lines = ["I can answer questions about:"]
    for i, entry in enumerate(knowledge, 1):
        lines.append(f"  {i}. {entry['topic']}")
    return "\n".join(lines)


def format_answer(entry):
    return f"[{entry['topic']}]\n{entry['answer'].strip(chr(10))}"


def not_found(results):
    msg = "Sorry, I don't have a good answer for that yet."
    suggestions = [knowledge[i]["topic"] for score, i in results if score > 0]
    if suggestions:
        msg += "\nDid you mean one of these?\n"
        msg += "\n".join(f"  - {t}" for t in suggestions)
    else:
        msg += "\nType 'topics' to see what I can answer."
    return msg


def answer_comparison(question):
    # for "difference between X and Y" one entry must cover BOTH X and Y,
    # otherwise we would end up giving the answer for some other pair
    subjects = list(dict.fromkeys(question_tokens(question)))
    if not subjects:
        return "Which two things would you like me to compare?"

    for score, i in search(question, top_k=len(knowledge)):
        if all(word in doc_sets[i] for word in subjects):
            return format_answer(knowledge[i])

    known = []
    unknown = []
    for word in subjects:
        topic = None
        for score, i in search(word, top_k=4):
            if score >= threshold and " vs " not in knowledge[i]["topic"]:
                topic = knowledge[i]["topic"]
                break
        if topic:
            known.append((word, topic))
        else:
            unknown.append(word)

    msg = "I don't have a direct comparison for: " + ", ".join(subjects) + "."
    if known:
        msg += "\nBut I can explain these separately:"
        for word, topic in known:
            msg += f"\n  - {topic}  (ask: 'what is {word}?')"
    if unknown:
        msg += "\nI don't have anything on: " + ", ".join(unknown)
    return msg


def get_answer(question):
    q = question.strip()
    low = q.lower()

    if q == "":
        return "Please type a question about Python."

    reply = small_talk(q)
    if reply:
        return reply

    if low == "help":
        return help_text
    if low in ("topics", "list topics"):
        return show_topics()

    if is_comparison(q):
        return answer_comparison(q)

    results = search(q, top_k=len(knowledge))
    # prefer normal topics over the "X vs Y" ones for simple questions
    adjusted = []
    for score, i in results:
        if " vs " in knowledge[i]["topic"]:
            score = score * 0.5
        adjusted.append((score, i))
    adjusted.sort(reverse=True)
    adjusted = adjusted[:3]

    best_score, best_index = adjusted[0]
    if best_score >= threshold:
        return format_answer(knowledge[best_index])
    return not_found(adjusted)


help_text = """Ask me anything about Python in plain English, for example:
  - How do I add an item to a list?
  - What is the difference between list and tuple?
  - Explain exception handling

Commands:  topics = see what I know  |  help = show this  |  quit = exit"""


def main():
    print("-" * 50)
    print("  Python Q&A Chatbot  (type 'help' or 'quit')")
    print("-" * 50)

    while True:
        try:
            question = input("\nYou: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break

        if question.strip().lower() in ("quit", "exit", "bye", "q", "goodbye"):
            print("Bot: Goodbye! Happy coding!")
            break

        print("\nBot:", get_answer(question))


if __name__ == "__main__":
    main()
