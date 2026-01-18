def longest_mirrored_phrase(s):
    length_of_given_string=len(s)
    palindrome_maximum_length=1
    index_start=0

    for i in range(length_of_given_string):
        L=i
        R=i

        while L>=0 and R<length_of_given_string and s[L]==s[R]:
            palindrome_current_length=(R-1)-(L-1)+1
            if palindrome_current_length>palindrome_maximum_length:
                palindrome_maximum_length=palindrome_current_length
                index_start=L
            L-=1
            R+=1

        L=i
        R=i+1
        while L>=0 and R<length_of_given_string and s[L]==s[R]:
            palindrome_current_length = (R-1)-(L-1) + 1
            if palindrome_current_length>palindrome_maximum_length:
                palindrome_maximum_length=palindrome_current_length
                index_start=L
            L-=1
            R+=1

    longest_phrase=s[index_start:index_start+palindrome_maximum_length]
    return longest_phrase

s=str(input("Enter string: "))
if not (1 <= len(s) <= 10 ** 5):
    print ("String should be 1<=len(s)<=10**5 for this challenge")
else:
    answer=longest_mirrored_phrase(s)
    print("Longest Palindromic phrase is:",answer)
