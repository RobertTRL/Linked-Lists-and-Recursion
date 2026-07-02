from linked_list import LinkedList

if __name__ == "__main__":
    """
    Use this file to create a LinkedList instance and perform operations 
    like insertion, recursion-based sum, search, and reverse.
    """

    # 1) Create a LinkedList instance
    numbers = LinkedList()

    # 2) Insert some sample data using insert_at_front or insert_at_end
    numbers.insert_at_end(10)
    numbers.insert_at_end(20)
    numbers.insert_at_end(30)
    numbers.insert_at_end(40)

    # 3) Display the list to verify insertion
    print("Initial list:")
    numbers.display()

    # 4) Call recursive_sum and print the result
    total = numbers.recursive_sum()
    print(f"Sum of all nodes: {total}")

    # 5) Call recursive_search with a target and print result
    target = 30
    found = numbers.recursive_search(target)
    print(f"Is {target} in the list? {found}")

    target_missing = 99
    found_missing = numbers.recursive_search(target_missing)
    print(f"Is {target_missing} in the list? {found_missing}")

    # 6) Call recursive_reverse, then display the reversed list
    numbers.recursive_reverse()
    print("Reversed list:")
    numbers.display()