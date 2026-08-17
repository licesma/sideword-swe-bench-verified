

def total_seconds(delta):

    mu_sec = 1e-6

    return delta.seconds + delta.microseconds * mu_sec
