# def ft_tqdm(time):
#    for i in range(time):
#         yield i 

def gen(lst):
    """Générateur de test."""
    for x in lst:
        print("gen avant yield", x)
        yield x
        print("gen après yield", x)


for elem in gen(range(3)):
    print("  corps de la boucle", elem)