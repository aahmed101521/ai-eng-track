# 3.1.2 Text
1. Strings are represented by the data type str
2. They are enclosed by "", ''.
3. Numbers can be string as well.
4. "\" escape character canot be used inside strings to denote certain characters
5. "\n" in print can push it to the next line, \t is used for tab which is equivalent to 4 spaces.
6. "*" and "+" can be used with strings
7. Two or more string with '' next to each other concatenate. Useful during the use of long texts. Although won't work with variabls or expressions
Strings can be indexed. text = "python". text[0] is 'p'. text[-1] is 'n'. text[1:3] is 'yt'. 
str does not support assignment
text.capitalize() makes everything capital
.lower() and .casefold() are used to lowercasing
str.center(width, fillchar=' ', /) is used for padding on each side
str.count(sub[, start[, end]]) Return the number of non-overlapping occurrences of substring sub in the range [start, end]. Optional arguments start and end are interpreted as in slice notation.
str.encode(encoding='utf-8', errors='strict') Return the string encoded to bytes. encoding defaults to 'utf-8';
str.endswith(suffix[, start[, end]]), Return True if the string ends with the specified suffix, otherwise return False. suffix can also be a tuple of suffixes to look for. With optional start, test beginning at that position.



# 7.1.1
1. print(f'The value of pi is approximately {math.pi:.3f}.'). The value of pi is approximately 3.142.
2. Passing an integer after the ':' will cause that field to be a minimum number of characters wide. This is useful for making columns line up.
The = specifier can be used to expand an expression to the text of the expression, an equal sign, then the representation of the evaluated expression.

# 7.1.2
1.Basic usage of the str.format() method looks like this:
print('We are the {} who say "{}!"'.format('knights', 'Ni'))
We are the knights who say "Ni!"

# 7.1.3. Manual string formatting
The str.rjust() method of string objects right-justifies a string in a field of a given width by padding it with spaces on the left. There are similar methods str.ljust() and str.center(). These methods do not write anything, they just return a new string. If the input string is too long, they don’t truncate it, but return it unchanged; this will mess up your column lay-out but that’s usually better than the alternative, which would be lying about a value. (If you really want truncation you can always add a slice operation, as in x.ljust(n)[:n].)

There is another method, str.zfill(), which pads a numeric string on the left with zeros. It understands about plus and minus signs

# 7.1.4. Old string formatting
The % operator (modulo) can also be used for string formatting. Given format % values (where format is a string), % conversion specifications in format are replaced with zero or more elements of values. This operation is commonly known as string interpolation

# 5. Data Structures
## 5.1
1. list.append(value, /) Add an item to the end of the list
2. list.extend(iterable, /) Extend the list by appending all the items from the iterable.
3. list.insert(index, value, /)
Insert an item at a given position. The first argument is the index of the element before which to insert, so a.insert(0, x) inserts at the front of the lis
4. list.remove(value, /) Remove the first item from the list whose value is equal to value. It raises a ValueError if there is no such item.
5. list.pop(index=-1, /)
Remove the item at the given position in the list, and return it. If no index is specified, a.pop() removes and returns the last item in the list. It raises an IndexError if the list is empty or the index is outside the list range.
6. list.clear()
Remove all items from the list. Similar to del a[:].
7. list.index(value[, start[, stop]])
Return zero-based index of the first occurrence of value in the list. Raises a ValueError if there is no such item.
8. list.count(value, /)
Return the number of times value appears in the list.
9. list.reverse()
Reverse the elements of the list in place.
10. list.copy()
Return a shallow copy of the list. Similar to a[:].


### 5.1.1
The list methods make it very easy to use a list as a stack, where the last element added is the first element retrieved (“last-in, first-out”). 

### 5.1.2
It is also possible to use a list as a queue, where the first element added is the first element retrieved (“first-in, first-out”); however, lists are not efficient for this purpose. While appends and pops from the end of list are fast, doing inserts or pops from the beginning of a list is slow (because all of the other elements have to be shifted by one). we need lis.popleft()

### 5.1.3
List comprehensions provide a concise way to create lists. Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to create a subsequence of those elements that satisfy a certain condition.

### 5.1.4
Nested List Comprehensions: The initial expression in a list comprehension can be any arbitrary expression, including another list comprehension.

### 5.1.5. Unpacking in Lists and List Comprehension
The section on Unpacking Argument Lists describes the use of * to “unpack” the elements of an iterable object, providing each one separately as an argument to a function. Unpacking can also be used in other contexts, for example, when creating lists. When specifying elements of a list, prefixing an expression by a * will unpack the result of that expression, adding each of its elements to the list we’re creating

## 5.2
There is a way to remove an item from a list given its index instead of its value: the del statement. This differs from the pop() method which returns a value. The del statement can also be used to remove slices from a list or clear the entire list (which we did earlier by assignment of an empty list to the slice).

## 5.3. Tuples and Sequences
A tuple consists of a number of values separated by commas.

## 5.4 Sets
Python also includes a data type for sets. A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. Set objects also support mathematical operations like union, intersection, difference, and symmetric difference.

## 5.5. Dictionaries
Another useful data type built into Python is the dictionary (see Mapping types — dict, frozendict). Dictionaries are sometimes found in other languages as “associative memories” or “associative arrays”. Unlike sequences, which are indexed by a range of numbers, dictionaries are indexed by keys, which can be any immutable type; strings and numbers can always be keys. Tuples can be used as keys if they contain only strings, numbers, or tuples; if a tuple contains any mutable object either directly or indirectly, it cannot be used as a key. You can’t use lists as keys, since lists can be modified in place using index assignments, slice assignments, or methods like append() and extend().

## 5.6
When looping through dictionaries, the key and corresponding value can be retrieved at the same time using the items() method.


# 9 Classes
Classes provide a means of bundling data and functionality together. Creating a new class creates a new type of object, allowing new instances of that type to be made. Each class instance can have attributes attached to it for maintaining its state. Class instances can also have methods (defined by their class) for modifying its state.

# What is the difference between a class and an object?

A class is a blueprint, while an object is an individual instance created using that blueprint. A class is a blueprint that defines the attributes and methods of a particular type of object. An object is an instance of a class that can hold its own data and use methods defined by the class. Multiple objects an be created by the class. 

# What does __init__ run?

__init__ is a special method that python automatically calls when a new instance of a class is created. Its purpose is to initialize the object's attributes and establish its initial state.  

# What is self?

self is a reference to the current instance of a class. It allows instance methods to access and modify the attributes of that particular object and call its other methods. Python automatically passes the instance as the first argument when an instance method is called through an object.

# What is the difference between class variable and instance variable?

A class variable is defined at the class level and is shared by all instances of that class ny default. An instance variable belongs to a particular object and is usually defined by using self inside __init__() method. Each instance can maintain its own values independently. 

# Which methods does a dataclass write for you?
By default, @dataclass generates __init__, __repr__, and __eq__

# Why was p2 == p3 False in point.py but True in point_dc.py?
Because point.py inherits object.__eq__ (checking memory identity, so separate instances are False), whereas point_dc.py's @dataclass generates __eq__ to compare field values (True when x and y match).

# What does -> float mean, and does Python check it when the code runs?
-> float is a return type annotation telling readers, editors, and static type checkers (like mypy) that the function is expected to return a float—and no, Python does not enforce or check it at runtime, so returning an int or str won't crash on that annotation alone.

# How do you count words with a dictionary? Write the idea in plain words, without code.
You start with an empty dictionary—think of it as a tally sheet where each word is a label and its value is the running count—and then go through the text one word at a time. For each word (usually after normalizing case and punctuation so "Goal" and "goal" count together), you look it up on the sheet: if it isn't there yet, you add it with a count of one; if it is already there, you increase its count by one. When you finish scanning every word, the dictionary holds the total frequency of each word.