
# Input: s = "the sky is blue"
# Output: "blue is sky the"

def reverseWords(s: str) -> str:
    temp_list = []
    output_string = ""
    for word in s.split():
        temp_list.append(word)
    for i in range(len(temp_list)-1,-1,-1):
        output_string += temp_list[i]
        if i != 0:
            output_string += " "
    return output_string

    # words = s.split()
    # left = 0
    # right = len(words)-1
    # while left < right:
    #     temp = words[left]
    #     words[left] = words[right]
    #     words[right] = temp
    #     left += 1
    #     right -= 1
    # return " ".join(words)