text_file = "day_01.txt"
least_n = 3
least_nums = [None] * least_n
least_len = len(least_nums)
num_dict = {}
with open(text_file, "r") as file:
    for line in file:
        num = int(line.strip())
        if num in num_dict:
            num_dict[num] += 1
        else:
            num_dict[num] = 1
    for key in num_dict:
        for i in range(least_len):
            if least_nums[i] is None or num_dict[key] < num_dict[least_nums[i]]:
                for j in range(least_len-1, i, -1):
                    least_nums[j] = least_nums[j-1]
                least_nums[i] = key
                break
    print(least_nums)
    mult = 1
    for least_num in least_nums:
        print(least_num)
        print(num_dict[least_num])
        mult*=least_num
    print(mult)
