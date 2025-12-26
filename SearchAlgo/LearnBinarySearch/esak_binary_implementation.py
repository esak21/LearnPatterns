

def esak_binary_search(data:list[int], target:int):
    """ Lets Search the array elements using the binary search algorithm """
    low = 0
    high = len(data) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = data[mid]

        if guess == target:
            return mid

        if guess > target:
           high = mid -1

        else:
           low = mid +  1

    return -1




if __name__ == "__main__":

    data = [1,4,5,6,7,12,13,16,23,26,34,45,56,67]

    element_to_search = 12

    position = esak_binary_search(data, element_to_search)
    print(f"position of element {element_to_search} is {position}")

    names = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank"]
    target_name = "David"



    # position = esak_binary_search(names, target_name)
    # print(f"position of element {target_name} is {position}")
