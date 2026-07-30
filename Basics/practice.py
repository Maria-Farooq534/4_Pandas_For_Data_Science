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





# def get_parenthesized_regions(s):
#     ans = []
#     open_brac = None
#     close_brac = None
#     for i in range(len(s)):
        
#         if s[i] == "(":           
#             open_brac = i

        
#         if s[i] == ")":
#             close_brac = i

#             if open_brac is not None:
#                 inner_str = s[open_brac + 1 : close_brac]
#                 ans.append(inner_str)
#                 open_brac = None

#     return ans

# if __name__ == "__main__":

#     def test(s):
#         print(
#             "get_parenthesized_regions('{}') is {}".format(
#                 s, get_parenthesized_regions(s)
#             )
#         )
#         pass

#     test("")
#     test("abc")
#     test("a(bcde)fgh")
#     test("abc(def)ghi(jkl)")
#     test("hello)world(apple)")
#     test("apple(bear)(cat)(dog")
#     test("(hello)world)apple(bear)cat(dog)fr(og")
#     test("a(b)c(d)e(f)(g)hi(jkl)(m)(ab)(c)xyz(ef)")
#     pass

def f(x):
    if (x == 7):
        raise ValueError("f(7) is illegal")
    return (x+3)*2

def g(x,y):
    if (not isinstance(x,int)):
        raise TypeError("x must be an int in g(x,y)")
    return x + f(y)

def h(x,y):
    try:
        return g(x,y-3)
    except ValueError as e:
        print(e)
        return 42
    pass

def main():
    for (i,j) in [(1,2), ('hello', 4), (3,10), (4,3)]:
        try:
            print("i= " + str(i) + " j = " + str(j))
            print(str(h(i,j)))
        except TypeError as e:
            print(e)
            pass
        pass
    pass


main()