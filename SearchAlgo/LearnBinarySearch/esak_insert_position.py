

def esak_insert_position(data:list[int], target:int):
    low = 0
    high = len(data) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = data[mid]

        if guess < target:
            low = mid + 1

        if guess > target:
            high = mid - 1

    return low


if __name__ == "__main__":

    data = [1,4,5,6,7,12,13,16,23,26,34,45,56,67]

    element_to_search = 32

    position = esak_insert_position(data, element_to_search)
    print(f"position of element {element_to_search} is {position}")