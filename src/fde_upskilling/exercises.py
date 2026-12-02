"""T2 Python core: 20 exercises.

How to use:
  1. Read the comment above a function. Replace `` with your solution.
  2. Run:  uv run src/fde_upskilling/exercises.py
     Each problem prints PASS / FAIL (with got vs expected) / TODO.
  3. Solve a few, commit. Aim: all 20 solved + committed.

Rules: write your own attempt first. No peeking at answers. Ask an LLM only to review.
"""

# ---------------------------------------------------------------- 1-4 TYPES


def type_name(value):
    # Return the type of value as a string: 3 -> "int", 2.5 -> "float",
    # "hi" -> "str", [1] -> "list", True -> "bool", None -> "NoneType".
    return type(value).__name__
    


def celsius_to_fahrenheit(c):
    # F = C * 9/5 + 32. Return a float rounded to 1 decimal.
    # 100 -> 212.0, 36.6 -> 97.9
    return round((c *  9/5 + 32),1)
    


def is_even(n):
    # Return True if the integer n is even, else False. 4 -> True, 7 -> False.
    return n%2==0
    


def full_name(first, last):
    # Return "Last, First" with each part title-cased and extra spaces stripped.
    # ("  nishant ", "JAIN") -> "Jain, Nishant"
    return f"{last.strip(' ').title()}, {first.strip(' ').title()}"
    


# ---------------------------------------------------------------- 5-8 LOOPS


def sum_to_n(n):
    # Use a for loop (no formula, no sum()). Return 1 + 2 + ... + n. 5 -> 15, 0 -> 0.
    sum = 0
    for i in range (n+1) : 
        sum+=i
    return sum
    


def count_vowels(text):
    # Count a, e, i, o, u in text, ignoring case. "Hello World" -> 3.
    vowel_count = 0
    for x in text: 
        if x.lower() in ['a','e','i','o','u']: 
            vowel_count+=1
    return vowel_count
    


def fizzbuzz(n):
    # Return a list of strings for 1..n. Multiples of 3 -> "Fizz", of 5 -> "Buzz",
    # of both -> "FizzBuzz", otherwise the number as a string.
    # 5 -> ["1", "2", "Fizz", "4", "Buzz"]
    ans = []
    for i in range(1,n+1): 
        val = ""
        if(i%3==0): 
            val += "Fizz"
        if(i%5==0):
            val += "Buzz"
        if(i%3!=0 and i%5!=0):
            val += str(i)
        ans.append(val)
    return ans
    


def first_repeated(items):
    # Return the first item that appears a second time while scanning left to right.
    # Return None if nothing repeats. [3, 1, 4, 1, 3] -> 1, [1, 2, 3] -> None.
    visited = set()
    for x in items: 
        if x in visited : 
            return x
        visited.add(x)
    return None
    


# ------------------------------------------------------------ 9-12 FUNCTIONS


def power(base, exp=2):
    # Default argument (exp defaults to 2). power(3) -> 9, power(2, 10) -> 1024.
    return base**exp
    


def average(*nums):
    # Variable arguments (*args). Return the mean as a float, or 0.0 if no numbers.
    # average(1, 2, 3, 4) -> 2.5, average() -> 0.0
    if(len(nums)==0):
        return 0
    sum = 0 
    for x in nums: 
        sum+=x
    return sum/(len(nums))
    


def min_max(nums):
    if(len(nums)==0):
        return (None, None)
    # Return a tuple (smallest, largest) using a loop. Do NOT use min() or max().
    # [3, 9, -2, 5] -> (-2, 9). Empty list -> (None, None).
    minn = nums[0]
    maxx = nums[0]
    for x in nums: 
        if x > maxx : 
            maxx = x 
        if x<minn: 
            minn = x
    return (minn,maxx)
    


def build_profile(name, **details):
    # Keyword arguments (**kwargs). Return a dict with "name" first, then the extras.
    # build_profile("Asha", city="Pune", age=30) -> {"name": "Asha", "city": "Pune", "age": 30}
    dict = {
        "name" : name
    }
    for key,val in details.items(): 
        dict[key] = val
    return dict
    


# ------------------------------------------------ 13-14 DICTS, SETS, SORTING


def word_count(text):
    # Return a dict of word -> count. Lowercase, split on whitespace.
    # "the cat the dog" -> {"the": 2, "cat": 1, "dog": 1}
    dict = {}
    for x in text.split(' '): 
        key  = x.lower()
        if key not in dict: 
            dict [key] = 0
        dict[key]+=1
    return dict
    


def unique_sorted(items):
    # Return a sorted list with duplicates removed. [3, 1, 3, 2, 1] -> [1, 2, 3]
    s = set()
    for x in items: 
        s.add(x)
    return sorted(s)
    


# ------------------------------------------------------- 15-18 COMPREHENSIONS


def squares_of_evens(nums):
    # One list comprehension: squares of the even numbers only.
    # [1, 2, 3, 4, 5, 6] -> [4, 16, 36]
    ans = [ x**2 for x in nums if x%2==0]
    return ans
    


def lengths_by_word(words):
    # One dict comprehension: word -> its length. ["hi", "hello"] -> {"hi": 2, "hello": 5}
    dict = {word : len(word) for word in words}

    return dict
    


def flatten(list_of_lists):
    # One list comprehension (two for-clauses): [[1, 2], [3], [4, 5]] -> [1, 2, 3, 4, 5]
    l = [y for sub_list in list_of_lists for y in sub_list]
    return l
    


def invert_dict(d):
    # Swap keys and values with a dict comprehension. {"a": 1, "b": 2} -> {1: "a", 2: "b"}
    dict = {val:key for key,val in d.items()}
    return dict
    


# ------------------------------------------------------------ 19-20 EXCEPTIONS


def safe_int(text, default=None):
    # Convert text to int. If it is not a valid integer, return default. Use try/except.
    # "42" -> 42, "abc" -> None, "abc" with default=0 -> 0
    try : 
        return int(text)
    except ValueError: 
        return None
    


def parse_age(text):
    # Convert text to an int age. If it is not an integer, raise
    # ValueError("age must be a number"). If outside 0..120, raise
    # ValueError("age out of range"). Otherwise return the int.
    # "30" -> 30, "abc" -> ValueError, "200" -> ValueError
    age = safe_int(text)
    if(age == None): 
        raise ValueError("age must be a number")
    elif(age>120 or age<0):
        raise ValueError("age out of range")
    else :
        return age
    


# ================================================================== CHECKER
# Do not edit below. (expected is a value, or an exception class to be raised.)

CASES = [
    (type_name, (3,), "int"),
    (type_name, (2.5,), "float"),
    (type_name, ("hi",), "str"),
    (type_name, ([1],), "list"),
    (type_name, (True,), "bool"),
    (type_name, (None,), "NoneType"),
    (celsius_to_fahrenheit, (100,), 212.0),
    (celsius_to_fahrenheit, (36.6,), 97.9),
    (is_even, (4,), True),
    (is_even, (7,), False),
    (full_name, ("  nishant ", "JAIN"), "Jain, Nishant"),
    (sum_to_n, (5,), 15),
    (sum_to_n, (0,), 0),
    (count_vowels, ("Hello World",), 3),
    (count_vowels, ("rhythm",), 0),
    (fizzbuzz, (5,), ["1", "2", "Fizz", "4", "Buzz"]),
    (fizzbuzz, (15,), ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
                       "11", "Fizz", "13", "14", "FizzBuzz"]),
    (first_repeated, ([3, 1, 4, 1, 3],), 1),
    (first_repeated, ([1, 2, 3],), None),
    (power, (3,), 9),
    (power, (2, 10), 1024),
    (average, (1, 2, 3, 4), 2.5),
    (average, (), 0.0),
    (min_max, ([3, 9, -2, 5],), (-2, 9)),
    (min_max, ([],), (None, None)),
    (build_profile, ("Asha",), {"name": "Asha"}),
    (word_count, ("the cat the dog",), {"the": 2, "cat": 1, "dog": 1}),
    (word_count, ("A a",), {"a": 2}),
    (unique_sorted, ([3, 1, 3, 2, 1],), [1, 2, 3]),
    (squares_of_evens, ([1, 2, 3, 4, 5, 6],), [4, 16, 36]),
    (lengths_by_word, (["hi", "hello"],), {"hi": 2, "hello": 5}),
    (flatten, ([[1, 2], [3], [4, 5]],), [1, 2, 3, 4, 5]),
    (invert_dict, ({"a": 1, "b": 2},), {1: "a", 2: "b"}),
    (safe_int, ("42",), 42),
    (safe_int, ("abc",), None),
    (parse_age, ("30",), 30),
    (parse_age, ("abc",), ValueError),
    (parse_age, ("200",), ValueError),
]


def run_checks():
    solved = set()
    todo = set()
    failed = set()
    for func, args, expected in CASES:
        label = f"{func.__name__}{args}"
        try:
            got = func(*args)
        except NotImplementedError:
            todo.add(func.__name__)
            print(f"TODO  {label}")
            continue
        except Exception as exc:  # noqa: BLE001
            if isinstance(expected, type) and isinstance(exc, expected):
                solved.add(func.__name__)
                print(f"PASS  {label} -> raised {type(exc).__name__}: {exc}")
            else:
                failed.add(func.__name__)
                print(f"FAIL  {label} -> crashed with {type(exc).__name__}: {exc}")
            continue
        if isinstance(expected, type):
            failed.add(func.__name__)
            print(f"FAIL  {label} -> expected {expected.__name__} to be raised, got {got!r}")
        elif got == expected:
            solved.add(func.__name__)
            print(f"PASS  {label} -> {got!r}")
        else:
            failed.add(func.__name__)
            print(f"FAIL  {label} -> got {got!r}, expected {expected!r}")

    total = len({c[0].__name__ for c in CASES})
    fully_ok = solved - failed - todo
    print(f"\nExercises fully passing: {len(fully_ok)}/{total}  (todo {len(todo)}, failing {len(failed)})")


if __name__ == "__main__":
    run_checks()
