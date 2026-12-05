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
