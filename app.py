appliance=[

{'app':'stove','watt':2000,'qty':2,'usage':3},
{'app':'bub','watt':11,'qty':5,'usage':6},
{'app':'tv','watt':45,'qty':1,'usage':20},
{'app':'plate','watt':3090,'qty':1,'usage':1},
]
total=0
for i in appliance:
    print(i['app'])

    total=total+i['watt'] *i['qty']*i['usage']
consumption=total/1000;
print(f"consumption:{consumption}kwhr")