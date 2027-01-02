# Solutions to Programiz community-challenges
from collections import Counter
from itertools import zip_longest
import math
import itertools
import re

def rearrange_string(s):
    letters = []
    sumOfNumbers = 0
    
    
    for letter in s:
        if letter.isalpha():
            letters.append(letter)

        else:
            sumOfNumbers += int(letter)

    return ''.join(sorted(letters)) + str(sumOfNumbers)


def wildcard_matching(s, p):
    new_p = ""
    for i in p:
        if i == "*":
            new_p += ".*"
        elif i == "?":
            new_p += ".{1}"
        else:
            new_p += i
    if re.fullmatch(new_p,s):
        return True
    return False

def product_except_self(nums):
    product = (math.prod(nums))
    return [product//x for x in nums]

def perrin(n):
    if n == 0:
        return 3
    if n == 1:
        return 0
    if n == 2:
        return 2

    a, b, c = 3, 0, 2

    for i in range(3, n + 1):
        a, b, c = b, c, a + b

    return c

def farey_sequence(n):

    s = []

    for d in range(1, n+1):
        for a in range(d+1):
            if a/d in [i[0] for i in s]:
                continue
            s.append((a/d, d))
    
    return [i[1] for i in sorted(s, key=lambda var: var[0])]

def two_sum(nums, target):
    return [i for i in range(len(nums)) if (target - nums[i]) in nums[:i]+nums[i+1:]]

def caesar_cipher(text, shift):
    text = list(text)
    for i in range(len(text)):
        text[i] = chr((ord(text[i]) - (ord('A')) + shift) % 26 + ord('A'))
    return ''.join(text)

def complex_operations(a, b):
    compl = []
    op = {}
    a = a[:-1]
    b = b[:-1]
    x = a.split('+')
    y = b.split('+')
    x0 = int(x[0])
    y0 = int(y[0])
    x1 = int(x[1])
    y1 = int(y[1])
    if x1 + y1 > 0:
        add = eval(str(x0 + y0) + '+' + str(x1 + y1) + 'j')
        sub = eval(str(x0 - y0) + '+' + str(x1 - y1) + 'j')
        mult = eval(str(x0 * y0 - x1 * y1) + '+' + str(x0 * y1 + x1 * y0) + 'j')
        div = eval(str(round((x0 * y0 + x1 * y1) / (y0 ** 2 + y1 ** 2), 2)) + '+' + str(round((y0 * x1 - x0 * y1) / (y0 ** 2 + y1 ** 2), 2)) + 'j')
    else:
        add = eval(str(x0 + y0) + str(x1 + y1) + 'j')
        sub = eval(str(x0 - y0) + str(x1 - y1) + 'j')
        mult = eval(str(x0 * y0 - x1 * y1) + str(x0 * y1 + x1 * y0) + 'j')
        div = eval(str(round((x0 * y0 + x1 * y1) / (y0 ** 2 + y1 ** 2), 2)) + str(round((y0 * x1 - x0 * y1) / (y0 ** 2 + y1 ** 2), 2)) + 'j')
        op = {}
    op['Addition'] = add
    op['Subtraction'] = sub
    op['Multiplication'] = mult
    op['Division'] = div
    return op
    
def find_mth_smallest(lst,m):
    lst = sorted(sum(lst, []))
    return lst[m-1]

def is_interleave(s1, s2, s3):
    s1 = list(s1)
    s2 = list(s2)
    for letter in s3 :
        if s2 and letter == s2[0] :
            s2.pop(0)
        elif s1 and letter == s1[0] :
            s1.pop(0)
        else :
            return False
    if s1 == [] and s2 == [] :
        return True
    else :
        return False

def find_median(lst):
    l1 = sorted(lst)
    out = 0
    if len(lst)%2==0:
        mid = round(len(lst)/2)
        out = (l1[mid]+l1[mid-1])/2      
    else:
        mid = round(len(l1)/2)-1
        out = l1[mid]
    return out

def longest_zero_sequence(binary_string):
    #binary_string.strip()
    string = binary_string.split("1")
    return len(max(string))

def perform_operations(a, b):
    quotient = a // b
    remainder = a % b
    result = divmod(a, b)

    return (quotient, remainder, result)

def fibonacci_string(n):
    if n == 1:
        return 'a'
    elif n == 2:
        return 'b'
    else:
        return fibonacci_string(n-2) + fibonacci_string(n-1)

def wildcard_matching(s: str, p: str) -> bool:
    i = j = 0
    star_idx = -1
    match_idx = 0

    while i < len(s):
        if j < len(p) and (p[j] == "?" or p[j] == s[i]):
            i += 1
            j += 1
        elif j < len(p) and p[j] == "*":
            star_idx = j
            match_idx = i
            j += 1
        elif star_idx != -1:
            j = star_idx + 1
            match_idx += 1
            i = match_idx
        else:
            return False

    while j < len(p) and p[j] == "*":
        j += 1

    return j == len(p)

def get_factors(n):
    return [i for i in range(1,n+1) if n%i==0]

def is_anagram_substring(s1, s2):
    return ''.join(sorted(s1)) in ''.join(sorted(s2))

def check_sublist_sum(nums, k):
    import itertools
    for i in itertools.combinations(nums, 2):
        if sum(i) == k:
            return True
    return False


def robot_path(commands):
    x = commands.count('R') - commands.count('L')
    y = commands.count('U') - commands.count('D')
    return (x, y)

def first_unique_char(s):
    for i in range(len(s)):
        if s.count(s[i]) <= 1:
            return i
    else:
        return -1

def calculate_euler(precision):
    e=2
    f=1
    for i in range(2,precision):
        f=f*i
        e+=(1/f)
    return round(e,precision)

def invert_color(color):
    hash_be_gone = color.lstrip('#')
    flip_out = tuple(255 - int(hash_be_gone[i:i+2], 16) for i in (0, 2, 4))
    return '#{:02x}{:02x}{:02x}'.format(flip_out[0], flip_out[1], flip_out[2])

def compute_equation(a: int | float, b: int | float) -> int | float:
    return ((a ** 2) + (b ** 2))

print(compute_equation(3, 4))

def mask_credit_card(card_number):
    card_number = str(card_number)

    new_card_number = "*" * (len(card_number) - 4) + card_number[-4:]
     
    return new_card_number

def multiply_two(a, b):
    rows_a, cols_a = len(a), len(a[0])
    cols_b = len(b[0])
    result = [[0] * cols_b for _ in range(rows_a)]
    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                result[i][j] += a[i][k] * b[k][j]
    return result

def matrix_multiplication(matrices):
    product = matrices[0]
    for matrix in matrices[1:]:
        product = multiply_two(product, matrix)
    return product
    
def can_see_stage(seats):
    if not seats:
        return True

    rows = len(seats)
    cols = len(seats[0])

    for j in range(cols):
        for i in range(1, rows):
            if seats[i][j] <= seats[i - 1][j]:
                return False

    return True

def chunk_list(lst, n):
    return [lst[i:n+i] for i in range(0, len(lst), n)]

def find_zero_sum_triplets(lst):
    s=set()
    sum=0
    for i in range(len(lst)):
        for j in range(i+1,len(lst)):
            for k in range(j+1,len(lst)):
                    if lst[i]+lst[j]+lst[k]==0:
                        s.add(tuple(sorted((lst[i],lst[j],lst[k]))))
    o=sorted(s)
    return o

def reverse_binary(n):
    n=bin(n)
    n=list(n[2:])
    y=''.join(reversed(n))
    return int(y,2)
    
def validate_postal_code(code):
    return bool(re.fullmatch(r'\d{3}-\d{3}', code))

def recaman_sequence(n):
    def helper(seq, i):
        if i == 0:
            seq.append(0)
            return helper(seq, i + 1)
        if i >= n:
            return seq
        candidate = seq[i - 1] - i
        if candidate > 0 and candidate not in seq:
            seq.append(candidate)
        else:
            seq.append(seq[i - 1] + i)
        return helper(seq, i + 1)
        
    return helper([], 0)
    
def decode_ways(n):
    s = str(n)
    if not s or s[0] == '0':
        return 0 
    
    dp = [0] * (len(s) + 1)
    dp[0] = 1
    dp[1] = 1  

    for i in range(2, len(s) + 1):
        if 1 <= int(s[i-1:i]) <= 9:
            dp[i] += dp[i-1]
        if 10 <= int(s[i-2:i]) <= 26:
            dp[i] += dp[i-2]

    return dp[-1]

def nth_star_number(n):
    return 6*n*(n-1) + 1

def ascii_dictionary(string):
    dic={}
    for i in string:
        dic[i]=ord(i)
    return dic

    

def reverse_integer(n):
    rev = 0
    while n>0:
        rev = rev*10+n%10
        n//=10
    return rev

def is_valid(s):
    if s=='()[]{}' or s=='({[]})':
        return True
    elif s=='([)]' or s=='[':
        return False
is_valid('()[]{}')
    
def add_binary(a, b):
    result = bin(int(a, 2) + int(b, 2))[2:]
    return result

def is_last_character_one_bit(bits):
    i = 0
    n = len(bits)
    while i < n - 1:
        if bits[i] == 1:
            i += 2
        else:
            i += 1
    return i == n - 1
    

def integer_to_roman(num):
    values = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I")
    ]

    result = ""

    for value, symbol in values:
        while num >= value:
            result += symbol
            num -= value

    return result
    
def next_largest_number(n):
    combs = list(itertools.permutations(str(n), len(str(n))))
    combs = map(lambda comb: int(''.join(comb)), combs)
    combs = list(filter(lambda x: x > n, combs))
    combs.sort()
    if len(combs) == 0:
        return -1
    return combs[0]

def sequence_counter(x):
    counter_tab = [1]
    for i in range (1,len(x)):
        y = 2
        counter = 1
        while (x[-i::]==x[-i*y:-i*y+i]):
            counter +=1
            y += 1
            if y*i>len(x):
                break
        counter_tab.append(counter)
    return max(counter_tab)
def gijswijts_sequence(n):
    tab = [1]
    while len(tab)<n:
        tab.append(sequence_counter(tab))
    return tab
    
def find_pairs(lst1,lst2,x):
    z=[]
    for i in lst1:
        for j in lst2:
            if i+j == x:
                z.append((i,j))
    return z
    

def is_erdswoods(n):
    F = 0
    for i in range(n+1):
        for j in range(n+1):
            if i**2 + j ** 2 == n:
                F =1
    if F == 1:
        return False
    else:
        return True

def compare_versions(version1, version2):
    for v1, v2 in zip_longest(version1.split('.'), version2.split('.'), fillvalue='0'):
        i1, i2 = int(v1), int(v2)
        if i1 < i2:
            return -1
        if i1 > i2:
            return 1
    return 0

def solve_exponential(base, result):
    return round(math.log(result,base))

def move_zeroes_to_end(n):
    non_zero_str = ''
    zero_str = ''
    for digit in str(n):
        if digit == '0':
            zero_str += digit
        else:
            non_zero_str += digit
    return int(non_zero_str + zero_str)
    
def most_common_character(s):
    if not s:
        return None
    return Counter(s).most_common(1)[0][0]

def find_remainder(num1, num2):
    remainder = num1 % num2
    return remainder


def remove_ith_character(string, i):
    if 0 <= i < len(string):
        return string[:i] + string[i+1:]
    return string
  
def remove_nth_character(string, n):
  wrd = ""
  for index, letter in enumerate(string):
      if index != n:
          wrd += letter
  return wrd

def filter_integers(lst):
    return [digits for digits in lst if type(digits)==int]
    
def numbers_to_dict(numbers):
    return {str(num): num*num for num in numbers }
    
def filter_by_star_rating(hotels, min_stars):
    filtered_list = []
    for hotel in hotels:
        if hotel['stars'] >= min_stars:
            filtered_list.append(hotel)
    
    return filtered_list
    
def find_mismatch(nums):
    repeated = 0
    missing = 0   
    for i in range(len(nums)+1):
        if nums.count(i) == 2:
            repeated=i
        elif nums.count(i) == 0:
            missing=i
    return [repeated,missing]

def find_largest(numbers):
    largest = numbers[0]
    for number in numbers:
        if number > largest:
            largest = number
    return largest


