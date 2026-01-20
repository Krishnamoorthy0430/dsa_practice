# Check if given string is a palindrome using 2 pointer technique

def check_palindrome(word):

       left = 0
       right = len(word) - 1

       while left < right:

              if word[left] != word[right]:
                     return word + " is not a palindrome"
              
              left += 1
              right -= 1

       return word + " is a palindrome"

print(check_palindrome("racecar"))
print(check_palindrome("hello"))
print(check_palindrome("madam"))
print(check_palindrome("Malayalam".lower()))