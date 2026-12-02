import statistics

def find_smallest(lists):
    return [min(outer_list) for outer_list in lists]
    

def find_standard_deviation(numbers):
    return round(statistics.stdev(numbers), 2)


def count_parameters(*args):
    return len(args)


def find_vowel_words(sentence):
    vowel = []
    vowels = "aeiouAEIOU"
    words = sentence.split(" ")
    for letters in words:
        for l in vowels:
            if letters.startswith(l):
                vowel.append(letters)
    return vowel


def match_last_item(lst):
    if "".join(lst[:-1]) == lst[-1]:
        return True
    return False
   

def memorial_cost(prices):
    split_ = prices.split(" ")
    total = 0
    for n in split_:
        total += int(n)
    return total

def sum_of_squares(numbers):
    return sum([n**2 for n in numbers])

def number_to_dashes(n):
    return "-" * n
    
def repeat_last_char(string, n):
    return string[:-1] + string[-1]*n

def factorial(n):
    if n ==0:
        return 1
    return factorial(n-1) * n
    
def count_arguments(*args):
    return len(args)
# def index_shuffle(txt):
#     even = ""
#     odd = ""
#     for index, char in enumerate(txt, start=1):
#         if index % 2 == 0:
#             even += char
#         else:
#             odd += char

#     return odd + even

def index_shuffle(txt):
    return txt[::2] + txt[1::2]

def min_removals(nums):
    return sum(nums) % 2

def last_digit(n):
    to_str= str(n)
    return int(to_str[-1])

def is_subset(list1, list2):
    if not list1:
        return True 
    for items in list1:
        for num in list2:
            if items == num:
                return True
    return False

def largest_swap(num):
    strs = str(num)
    return strs > strs[::-1]
    
def double_letters(s):
    w= ""
    for e in s:
        w += e*2
    return w

def bill_split(amount, friends):
    percent= (20/100) * amount
    total = (amount + percent ) / friends
    return round(total, 2)

def max_value(s):
    digits = [int(char) for char in s.split()]
            
    if not digits:
        return 0

    total = digits[0]
    for d in digits[1:]:
        total = max(total + d , total * d)
                                                
    return total
    
def has_spaces(s):
    return any(char.isspace() for char in s)
    

def first_nonrepeated(s):
    for letter in s:
        if s.count(letter) == 1:
            return letter
    return ""
    
nu = 12345
print(last_digit(nu))

numbers= [9,11,7]
print(min_removals(numbers))

inputs = ['a', 'b', 'c', 'd','abcd']

out = ["abc", "def", "ghi", "abcdefghis"]

sentence = "I How AM my Emmannuel friend Enyung"
std = [1,2,3,4,5]
lst = [[1,2,3], [4,5,6], [7,8,9]]
ls = [[10, 20], [30, 40], [50, 60]]


print(find_smallest(lst))
print(find_smallest(ls))
print(find_standard_deviation(std))
print(count_parameters(1,2,3,4,5,6))
print(find_vowel_words(sentence))
print(match_last_item(out))
print(memorial_cost('10 20 30 40'))
print(sum_of_squares([2,3,4]))
print(number_to_dashes(5))
print(repeat_last_char("hello", 3))
print(factorial(5))
print(index_shuffle("abcdef"))
print(index_shuffle("hello"))
