def speed_check(speed_mph, speed_limit_kph):
    mph_in_kph = speed_mph * 1.60934
    
    if mph_in_kph <= speed_limit_kph:
        return 'Not Speeding'
    elif mph_in_kph <= speed_limit_kph + 5:
        return 'Warning'
    else:
        return 'Ticket'
    
    return speed_mph
