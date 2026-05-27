list = [1,2,3,4,9]

def sorted_list(list):
    is_sorted = True
    for i in range(len(list)):
        if list[i] == min(list[i::]):
            continue
        else:
            is_sordet = False
            print(is_sordet)
            return is_sordet

    print(is_sorted)
    return is_sorted


sorted_list(list)