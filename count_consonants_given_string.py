def count_consonants_given_string(s):
    v = ['a','e','i','o','u']
    l =[]
    for i in s:
        if i not in v:
            l.append(i)
    print(len(l))
    
s = input('enter string:')
s1 = s.lower()
count_consonants_given_string(s1)