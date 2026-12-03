def verify_card_number(digits):

    digits = digits.replace('-', '').replace(' ', '')
    
    if not digits or not digits.isdigit():
        return 'INVALID'

    inverted_digits = digits[::-1]
    total_sum = 0

    for i, d in enumerate(inverted_digits):
        value = int(d)

        if i % 2 == 1:
            value = value * 2
            if value > 9:
                value = value - 9
        
        total_sum = total_sum + value

    if total_sum % 10 == 0:
        return 'VALID!'
    else:
        return 'INVALID!'
