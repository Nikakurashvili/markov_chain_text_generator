# this code reads .txt file
# cleans text from punctuation marks 
# and places words into a list

# it cerates a markovs chain(dict)
# where a key is a cuurent state
# and value is a list of vvalues
# and each one of them is a potential
# next state

# we choose random value from a list
# which is inserted into a generator
# and change a key

# then from a generator we create a string
# with a certain lenght and starting point

import random
# with open('rapture_lyrics.txt') as f:
with open('from_a_logical_point_of_view_lyrics.txt') as f:
    f = f.read().replace(',', '').replace('.', '').lower().replace('!', '').replace('?', '').split()
    # f = f.read()
    # print(f)

    # N2
    while (N := input('enter a number(1, 2 or 3): ')) not in ('1', '2', '3'):
        print('error try again!')

    N = int(N)
    chain = {}
    if N == 3:
        for i in range(len(f)):
            l = []

            for j in range(len(f)):
                if (f[i], f[i+1], f[i+2]) == (f[j], f[j+1], f[j+2]):
                    l.append(f[j+3])
                if j+2 == len(f) - 2:
                    break
            chain[(f[i], f[i+1], f[i+2])] = l
            if i+2 == len(f) - 2:
                break

        options = list(chain.keys())
        start = random.choice(options)

        def generate(chain, start, length):
            '''
            start- certain key
            lenght- how many words we want
            '''
            for _ in range(length):
                if start not in chain.keys():
                    break
                y = random.choice(chain[start])
                yield y
                start = (start[1], start[2], y)


    elif N == 2:
        for i in range(len(f)):
            l = []

            for j in range(len(f)):
                if (f[i], f[i+1]) == (f[j], f[j+1]):
                    l.append(f[j+2])
                if j+1 == len(f) - 2:
                    break
            chain[(f[i], f[i+1])] = l
            if i+1 == len(f) - 2:
                break

        options = list(chain.keys())
        start = random.choice(options)

        def generate(chain, start, length):
            '''
            start- certain key
            lenght- how many words we want
            '''
            for _ in range(length):
                if start not in chain.keys():
                    break
                y = random.choice(chain[start])
                yield y
                start = (start[1], y)


    elif N == 1:
        for i in range(len(f)):
            l = []
            if i+1 == len(f):
                break
            for j in range(len(f)):
                if j+1 == len(f):
                    break
                if f[i] == f[j]:
                    l.append(f[j+1])
            chain[(f[i],)] = l

        options = list(chain.keys())

        start = random.choice(options)

        def generate(chain, start, length):
            '''
            start- certain key
            lenght- how many words we want
            '''
            for _ in range(length):
                if start not in chain.keys():
                    break
                y = random.choice(chain[start])
                yield y
                start = (y,)


    # print(' '.join(generate(chain, ('fab', 'five'), 5)))
    # print(' '.join(generate(chain, ('you', 'want'), 20)))
    print(' '.join(generate(chain, start, 20)).capitalize())

