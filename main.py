def stalin_sort(data):
    if not data:
        return []

    sorted_list = [data[0]]

    for i in range(1, len(data)):

        if data[i] >= sorted_list[-1]:
            sorted_list.append(data[i])
        else:

            print(f"Element {data[i]} nie wykazał lojalności i został usunięty.")

    return sorted_list



numbers = [1, 2, 4, 3, 6, 5, 8]
result = stalin_sort(numbers)

print(f"Ostateczny wynik: {result}")