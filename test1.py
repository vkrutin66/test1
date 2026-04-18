

def check_balance(s):
    balance = 0
    for char in s:
        if char == '(':
            balance += 1
        elif char == ')':
            balance -= 1
        if balance < 0:  # They closed earlier than they opened
            return False
    return balance == 0


def check_num(s):
    balance = 0
    num = 0
    for char in s:
        if char == '(':
            balance += 1
        elif char == ')':
            if balance >= 1:
                num += 1
            balance -= 1
        if balance < 0:  # They closed earlier than they opened
            balance = 0
    return num


if __name__ == '__main__':
    print("Ведіть скобки: ")
    skob = input()
    print("Ваші скобки правильні ? " + str(check_balance(skob)))
    print("Кількість відкритих і закритих скобок: " + str(check_num(skob)))


