def Count_vowels_given_string(s):
    v = ['a','e','i','o','u']
    count_vowel = []
    for i in s:
        if i in v:
            count_vowel.append(i)
    print(len(count_vowel))   

s = input("Enter string:")
Count_vowels_given_string(s)