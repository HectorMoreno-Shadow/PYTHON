puertos = {
    "ssh": 22,
    "http": 80,
    "https": 443
}

for x in puertos:
    print( x, "=>", puertos[x])