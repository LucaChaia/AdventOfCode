text_file = "day_01.txt"
top_n = 3
top_nums = [None] * top_n
top_len = len(top_nums)
num_dict = {}
with open(text_file, "r") as file:
    for line in file:
        num = int(line.strip())
        if num in num_dict:
            num_dict[num] += 1
        else:
            num_dict[num] = 1
    for key in num_dict:
        for i in range(top_len):
            if top_nums[i] is None or num_dict[key] > num_dict[top_nums[i]]:
                for j in range(top_len-1, i, -1):
                    top_nums[j] = top_nums[j-1]
                top_nums[i] = key
                break
    print(top_nums)
    mult = 1
    for top_num in top_nums:
        mult*=top_num
    print(mult)
