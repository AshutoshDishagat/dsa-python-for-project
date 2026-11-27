def ana_numb(nums):

    max_num = max(nums)
    min_num = min(nums)
    sum_num = sum(nums)
    avg_num = sum_num / len(nums)

    print("Maximum number:", max_num)
    print("Minimum number:", min_num)   
    print("Sum of numbers:", sum_num)
    print("Average of numbers:", avg_num)

user_input = input("Enter numbers separated by spaces: ")
# nums = map(int, user_input.split())
# nums = [int(x) for x in user_input.split()]
nums = [int(x) for x in user_input.split()]

ana_numb(nums)    
