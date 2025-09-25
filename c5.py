#s=input()
#ca=0
#cd=0
#for char in s:
    #if char.isalpha():
        #ca+=1
    #if char.isdigit():
        #cd+=1
#print(ca,cd)

#count of vowels
#count of consonants
#counting space
#replace space with hyphen
#withot replace
#capitalize first char of each word in sentence
#reverse of longest word in sentence
#length of longest word in a sentence
#check whether a string is palindrome or not
#remove duplicates in a string
#find most repeated character in a string

#leetcode
#valid anagram
#panagram
#password validator
#roman to integer
#ispalindrome in leetcode

#s=input()
#c=0
#v='aeiouAEIOU'
#for char in s:
    #if char in v:
        #c+=1
#print(c)

#s=input()
#c=0
#v='aeiouAEIOU'
#for char in s:
    #if char not in v:
        #c+=1
#print(c)

#s=input()
#print(len(s))

#s=input()
#s=s.replace(" ","-")
#print(s)


#s=input("enter string:")
#s1=""
#for char in s:
    #if char.isspace():
        #s1='-'
    #else:
        #s1+=char
#print(s1)

#capitalize first letter
#s=input("enter string:")
#s=s.title()
#print(s)

#cap with no spce
#s=input("enter string:")
#words=s.split()
#res=''
#for word in words:
    #cap=word[0].upper()+word[1:]
    #res+=cap
#print(res)

#cap with empty space
#s=input("enter string:")
#words=s.split()
#res=''
#for word in words:
    #cap=word[0].upper()+word[1:]
    #res=res+' '+cap
#print(res)

#reverse
#s=input("enter string:")
#s1=''
#for i in range(len(s)-1,-1,-1):
    #s1+=s[i]
#print(s1)

#find the length of longest word in sentence
#s=input("enter string:")
#l=s.split()
#length=0
#for word in l:
    #if len(word)>length:
        #length=len(word)
        #lword=word
#print(length)
#print(lword)

#palindrome
#s=input("enter string:")
#if s==s[::-1]:
    #print("palindrome")
#else:
    #print("not palindrome")

#remove duplicates
#s=input("enter string:")       
#s1 = ''                   
#for char in s:
    #if char not in s1:
        #s1+=char
#print(s1)

          #/or/#

#s=input("enter string:")       
#s1 = ""                   
#for c in s:               
    #if c not in s1: s1 += c
#print("No repeats:", s1)  
#print("Most repeated:", max(s, key=s.count))

#find most repeated character in a string
#s=input("enter string:")
#freq={}
#for char in s:
    #if char not in freq:
        #freq[char]=1
    #else:
        #freq[char]+=1
#m=max(freq.values())
#for i in freq:
    #if freq[i]==m:
        #print(i)

        #/or/#

#s=input("enter string:") 
#most_char = max(s, key=s.count)
#print("Most repeated character:", most_char)

##password validator
#password=input("enter the password:")
#uc,lc,d,sp,cc=1,1,1,1,0
#sp_count=0
#fc=0
#c=0
#l=len(password)
#if not l<=6 and l<22:
    #c=1
#for i in range(l):
    #if password[i].isupper():
        #uc=0
    #if password[i].islower():
        #lc=0
    #if password[i].isdigit():
        #d=0
    #if password[i] in "!@#$%^&*":
        #sp_count+=1
    #if sp_count>=2:
        #sp=0
    #if i+1<l and password[i]==password[i+1]:
        #cc=1
#fc+uc+lc+d+sp+cc+c
#print(fc)

#palindrome
# s="malayalam"
# i,j=0,len(s)-1
# while i<=j:
#     if s[i]!=s[j]:
#         print(False)
#         break
#     i+=1
#     j-=1
# else:
#     print(True)
    

            

