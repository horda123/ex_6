def analyze_password(password, min_length, require_digit, require_upper, require_symbol, banned_words):
    problem = 0
    a = 0
    chyby = []
    if len(password) < min_length:
        problem += 1
        chyby.append(min_length)
    for i in password:
        if isdigit(i) == True:
            a += 1
    if a == 0
        problem += 1
        chyby.append(require_digit)
    else:
        require_digit = True
    return problem

def load_signal_from_txt(path):
    list = []
    with open ("ekg_signal.txt", "r") as file:
        list = file.readlines()

def signal_min(values):
    return min(values)

def signal_max(values):
    return max(values)

def signal_avg(values):
    a = 0
    for i in numbers:
        a += i
    return round(a / len(numbers), 2)

def plot_signal(values):
    return None

if __name__ == "__main__":
















