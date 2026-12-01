def selection_sort(num_list):

    for i in range(len(num_list)):
        min_index = i
        for j in range(i + 1, len(num_list)):
            if num_list[j] < num_list[min_index]:
                min_index = j
            
        if min_index != i:
            num_list[i], num_list[min_index] = num_list[min_index], num_list[i]

    return num_list
