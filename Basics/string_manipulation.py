"""
    For this assignment, you are going to practice a bit of string manipulation.
Specifically, what you are going to do is write a function

  def get_parenthesized_regions(s):

which takes in a string, such as

  "abc(def)ghi(jkl)"

and returns a list which has the substrings inside of the parentheses.  So
for the above input, your function would return the list
[ 'def', 'jkl' ] as there are two parenthesized regions, and they contain
'def' and 'jkl' respectively.   If there were no parenthesized regions,
your function would return the empty list.

For this assignment, you do not need to consider "nesting"---that is,
there will not be parentheses inside of other parentheses.  So you do
not need to consider inputs like  "a(b(cd)e)f".  However, after you
finish this assignment, we encourage you to contemplate how you would
handle nested parentheses.

Your function should ignore mismatched parenthesis.  If it encounters
a closed parenthesis with no correpsonding open parenthesis, it
should simply ignore it and proceed.  Likewise, if there is an unclosed
open parenthesis at the end of the string, the function should just ignore
that open parenthesis.  So

get_parenthesized_regions('hello)world(apple)') would return ['apple']
and
get_parenthesized_regions('apple(bear)(cat)(dog') would return ['bear', 'cat']

As usual, we have provided you with an output.txt that is the expected
output when you run the provided main. 


Hints:
  - Iterate over the string by index (for i in range(0, len(s))
  - Remember that you can keep track of the index of an open parenthesis in a variable
  - Remember that you can use string slicing to get the substring in a particular
    range of a string
    

"""

# s = "Th)is(is)parantheses(exercise)to(practice)it."

def get_paranthesizes_regions(s):
  ans = list()
  open_brace = None
  for i in range(len(s)):
    if s[i] == "(":
      open_brace = i
    if s[i] == ")":
      if open_brace is not None:
        result = s[open_brace + 1 : i]
        ans.append(result)
        open_brace = None
  return ans
      

print(get_paranthesizes_regions("This(is)paran)theses(exercise)to(practice)it."))

def check_str(s):
  print("get_paranthesizes_regions '({})' is {}" .format(s, get_paranthesizes_regions(s)))
         
check_str("This(is)paran)theses(exercise)to(practice)it.")


"""
# just for learning purpose
open_brace has 3 states here
1. its set to None before the loop starts. 
why?
bcz, in case if we could not find an openeing brace,  and then comes to slicing:  result = s[open_brace + 1 : i] but now, why error here? we already have a condition if open_brace is not None. Theny why we set open_brace to None even before the loop. 

ok, so if we dont have open_brace = None, and let say we dont have ( in the given string, so open_brace = i will never execcute.right
then let say we have string "Thisisme)." , so here we will find ) and cloce_brace is available. so , for s[i] = ")"
it means this code will be executed:

if s[i] == ")":
      if open_brace is not None:
        result = s[open_brace + 1 : i]
        ans.append(result)
        open_brace = None
        

so, when we run if s[i] == ")":, after this, the next line to be run is this:  if open_brace is not None:

so, we dont even have open_brace here, so there will be an error.

so, thats why we need to define open_brace = None before the loop starts. so, in case if open_brace = i is not executed. 
so, still the program did not crash.

2.
So, the 2nd state of open_brace variable is when we have open_brace = i 
so, here we actually assigned it a value.

3. 

Again, when we set it to None. this is the 3rd state of open_brace .

"""
