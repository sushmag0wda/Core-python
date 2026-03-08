'''1. Metacharacters * and +
* Metacharacter
# * means 0 or more occurrences of the previous character
# Range: 0 → ∞

# Example pattern
rama*

# Matches
ram        # a occurs 0 times
rama       # a occurs 1 time
ramaa      # a occurs multiple times
ramaaa

# Not Match
raaa       # missing "ram"
Example
Pattern: ab*cd*

# Matches
ac          # b = 0 times, d = 0 times
abbc        # b occurs multiple times
abbbcddd

# Not Match
abbcc       # structure incorrect
bcd         # missing starting 'a'
+ Metacharacter
# + means 1 or more occurrences
# Range: 1 → ∞
# Character must appear at least once

Example

Pattern: rama+

# Matches
rama
ramaa
ramaaa

# Not Match
ram        # a does not appear after 'rama'
raaaa

Example

Pattern: ab*c+d+

# Explanation
# b = 0 or more
# c = at least 1
# d = at least 1
2. Metacharacters ? , . and [ ]
? Metacharacter
# ? means 0 or 1 occurrence
# Range: 0 → 1

Example

Pattern: rama?

# Matches
ram
rama

# Not Match
ramaa
ramaaa
raaaa
. Metacharacter
# . means any single character or digit
# Only one character is allowed

Example

Pattern: a..d

# Matches
abcd
a1zd
a99d

# Not Match
a112d   # too many characters
dzed    # does not start with 'a'

Example

Pattern: a?b.*d+

# Explanation
# a?  → a occurs 0 or 1 time
# .*  → any characters any number of times
# d+  → d occurs 1 or more times
[ ] Character Class
# [ ] means match any ONE character inside brackets

Example

Pattern: abc[def123]

# Matches
abcd
abce
abcf
abc1
abc2
abc3

# Not Match
abc9
abcdef
abde

Example

Pattern: ab[0-9][a-z]*

# Explanation
# [0-9] → any digit
# [a-z]* → any lowercase letters (0 or more)

Matches

ab5a
ab0zzzzz
ab6bbbb

Not Match

abczz
ab888
3. Braces { } and Negation ^
Negation ^
# ^ inside brackets means NOT
# Match characters NOT listed in brackets

Example

Pattern: abc[^0-5]

# Matches
abcd
abcz

# Not Match
abc5
abc1
Quantifiers { }
{3}
# Exactly 3 occurrences

Example

Pattern: abc{3}

# Matches
abccc

# Not Match
abc
abcc
abcccc
{3,}
# Minimum 3 occurrences
# Maximum unlimited

Example

Pattern: abc{3,}

# Matches
abccc
abcccc
abccccc

# Not Match
abcc
{3,5}
# Minimum 3 and Maximum 5 occurrences

Example

Pattern: abc{3,5}

# Matches
abccc
abcccc
abccccc

# Not Match
abcc
abcccccc

✅ Simple Memory Trick

*  → 0 to many
+  → 1 to many
?  → 0 or 1
.  → any single character
[ ] → any one character from set
[^ ] → not these characters
{n} → exactly n
{n,} → n or more
{n,m} → between n and m'''

#regular expression
#match() function
#it is used to match the pattern from the starting of the string

'''import re
text="python is super easy "
regex=r"python"
r1=re.match(regex,text)
print(r1) #op:<re.Match object; span=(0, 6), match='python'>'''

# dot(.) meta character
#it is used to match any single character except new line character(\n)
'''import re
text="pyhton is super super super easy"
regex = r"."
r1=re.findall(regex,text)
print(r1) #op:['p', 'y', 'h', 't', 'o', 'n', ' ', 'i', 's', ' ', 's', 'u', 'p', 'e', 'r', ' ', 's', 'u', 'p', 'e', 'r', ' ', 's', 'u', 'p', 'e', 'r', ' ', 'e', 'a', 's', 'y']
'''
#escape(\) meta character
#it is used to match the special characters like . ^ $ * + ? { } [ ] \ | ( )
'''import re
text="pyhton is super super super easy."
regex = r"\."
r1=re.findall(regex,text)
print(r1) #op:['.']'''

#pipe(|) meta character
#it is used to match either one or another pattern
'''import re
text="python is super easy"
regex = r"is|super" #op:['is', 'super'] beacause both is and super are present in the text
#regex=r"or|was" #op:[] beacause or and was are not present in the text
#regex=r"was|is" #op:['is'] beacause is is present in the text not was
r1=re.findall(regex,text)
print(r1) #op:['is', 'super'] '''


#star (*) meta character
#star(*) means 0 or more occurences of the preceding element
'''import re
text = "a python is ython not pppython and pppppython"
regex = r"p*ython"
r1 = re.findall(regex, text)
print(r1) #op:['python', 'ython', 'pppython', 'pppppython']'''

#plus (+) meta character
#it will match one or more occurences of the preceding character
'''import re
text = "a python is ython not pppython and pppppython"
regex = r"p+ython"
r1 = re.findall(regex, text)
print(r1) #op:['python', 'pppython', 'pppppython']'''

#question mark (?) meta character
#it will match either 0 or 1 occurence of the preceding element
'''import re
text = "a python is ython not pppython and pppppython"
regex = r"p?ython"
r1 = re.findall(regex, text)
print(r1) #op:['python', 'ython', 'pppython', 'pppppython']'''

# hat (^) meta character
#it will match the pattern from the starting of the string
'''import re
text = "a python is ython not pppython and pppppython"
regex = r"^a"
r1 = re.findall(regex, text)
print(r1) #op:['a']'''

#dollar($) meta character
#it will match the pattern from the end of the string
'''import re
text = "a python is ython not pppython and pppppython"
regex = r"pppppython$"
#regex = r"python$"
#regex = r"pppython$" #it will match because pppython is inside pppppython
#regex = r"pppppython$" #it will match because pppppython ends with ppppython
r1 = re.findall(regex, text)
print(r1) #op:['pppppython']'''

#character set ([ ]) meta character
#it will match any one character from the given set of characters
'''import re
text = "a python is ython not pppython and pppppython"
#regex = r"[p]" #op :['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p', 'p']
regex = r"[aeiou]"
r1 = re.findall(regex, text)
print(r1) #op:['a', 'o', 'i', 'o', 'o', 'a', 'o', 'o', 'a', 'o', 'o']'''


#flower braces {} meta character
#it will match the pattern for the specified number of times
import re
text = "a python is ython not pppython and pppppython"
regex = r"p{2,3}ython" #it will match ppython and pppython
regex = r"p{,3}ython" #op: ['python', 'ython', 'pppython', 'pppython']
r1 = re.findall(regex, text)
print(r1)

