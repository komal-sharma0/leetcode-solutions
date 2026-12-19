#Approach 1: I used bruteforce method and tried to sort the both strings and then checked if their length is not equal, to immediately return false before moving further and after that I checked if their sorted versions are equal to return true otherwise False.
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      if len(s)!=len(t):
        return False
      else:
        return sorted(s)==sorted(t)

# Approach 2: I used counting method which is in dictionary as I initialized two empty dictionaries and then tried to iterate through both strings and counted appearance of its characters in dictionary and then verified if they match to return true otherwise false
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d={}
        e={}
        for ch in s:
            d[ch]=d.get(ch,0)+1
        for ch in t:
            e[ch]=e.get(ch,0)+1
        return d==e
        
