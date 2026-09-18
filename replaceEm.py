from itertools import product

""" -> ['nameA=valAs[0],nameB=valBs[0]', 
    'nameA=valAs[0],nameB=valBs[1]'
    ...
    'nameA=valAs[1],nameB=valBs[0]'
    ...
    'nameA=valAs[-1],nameB=valBs[-1]']"""
def nbtCrosser(names, valss):
    rst = []
    for combo in product(*valss):
        params = dict(zip(names,combo))
        rsti = ''
        itms = params.keys()
        j = 0
        for itm in itms: 
            j += 1
            rsti += itm+'='+params.get(itm)
            if j<len(itms): rsti+=','
        rst.append(rsti)
    return rst

def cmdGen(cmdi, argA, argB, nbt): 
    nbts = '['+str(nbt)+']'
    return str(cmdi)+' '+argA+nbts+' '+argB+nbts

ax = ['axis=x', 'axis=y', 'axis=z']
nsew = ['north','south','east','west']
tf = ['true','false']
tb = ['top','bottom']

cmd = '//replace'
typeAs = ['spruce_log', 'spruce_planks', 'spruce_slab', 'spruce_stairs', 'spruce_fence', 'spruce_pressure_plate', 'spruce_trapdoor']
typeBs = ['acacia_log', 'acacia_planks', 'acacia_slab', 'acacia_stairs', 'acacia_fence', 'acacia_pressure_plate', 'acacia_trapdoor']
nbts = [
    ax,
    [],
    ['type=bottom', 'type=top', 'type=double'],
    nbtCrosser(['facing','half'],[nsew, tb]),
    nbtCrosser(['south','north','west','east'], [tf, tf, tf, tf]),
    [],
    nbtCrosser(['facing', 'half', 'open'], [nsew, tb, tf])
]

assert len(typeAs) == len(typeBs) == len(nbts)
with open('output.txt', 'w', encoding='utf-8') as f:
    for i in range(len(typeAs)): 
        if len(nbts[i]) <= 0:
            f.write(cmd+' '+typeAs[i]+' '+typeBs[i]+'\n')
            continue
        for nbt in nbts[i]: 
            f.write(cmdGen(cmd, typeAs[i], typeBs[i], nbt)+'\n')