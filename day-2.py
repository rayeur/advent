

input = "11-22,95-115,998-1012"

def id_handler():
    fsplit = input.split(",")
    sf = "".join(map(str, fsplit))
    ids = sf.split("-")
    if any(a == b for a, b in zip(ids[0], ids[0][1:])):
        repeated_id = [0]
    return

    

print(id_handler())






def if_repeated():
    x = any(a == b for a, b in zip(ids, ids[1:]))
    print(x)
    return




