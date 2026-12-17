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
str.expandtabs() Return a copy of the string where all tab characters are replaced by one or more spaces, depending on the current column and the given tab size. 
str.find(sub[, start[, end]])¶
Return the lowest index in the string where substring sub is found within the slice s[start:end]. Optional arguments start and end are interpreted as in slice notation. Return -1 if sub is not found.
