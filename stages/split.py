import random

def split_dataset(samples, train=0.7, val=0.2):
    random.shuffle(samples)
    n = len(samples)
    return (
        samples[:int(train*n)],
        samples[int(train*n):int((train+val)*n)],
        samples[int((train+val)*n):]
    )
