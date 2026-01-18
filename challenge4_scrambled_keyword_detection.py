def scrambled_keyword_detection(s,p):
    ch_freq={}
    for i in p:
        ch_freq[i]=ch_freq.get(i,0)+1

    start_indices=[]

    windows_freq={}
    for i in range(len(p)):
        ch=s[i]
        windows_freq[ch]=windows_freq.get(ch, 0)+1

    if ch_freq==windows_freq:
        start_indices.append(0)

    for i in range(len(p), len(s)):
        left_char = s[i-len(p)]
        windows_freq[left_char] -= 1
        if windows_freq[left_char] == 0:
            del windows_freq[left_char]

        right_char=s[i]
        windows_freq[right_char]=windows_freq.get(right_char, 0)+1

        if windows_freq== ch_freq:
            start_indices.append(i-len(p)+1)

    print("Starting Indices:",start_indices)

s="cbaebabacd"
p="abc"
if not (1<=len(p)<=len(s)<= 10**5):
    print("Length of strings 's' and 'p' should be (1<=len(p)<=len(s)<= 10**5) for this challenge ")
scrambled_keyword_detection(s,p)
