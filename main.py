import random
import time
import constants

print("WELCOME TO DOUNGEONS & DRAGONS")
time.sleep(1)

Name = input('What is your name: ')
time.sleep(1)
print(f'Welcome {Name}, you are a traveler searching for the castle of riches. On your journey you will encounter both friends and foes, to defeat your enemies, you will roll a 20 sided die to determine the strength of your choice of attacking, healing, or attempting to befriend it')
time.sleep(1)
delay = input('Do you want delays on? (y/n):  ')
time.sleep(1)
hp = {}
hp_max = {}
inv = []
invCount = []
ItemDrop = None
DropRarity = None
gold = 0
found = int(random.randint(2,6))
hp['goblin'] = 10
hp_max['goblin'] = 10
hp[Name] = 20
hp_max[Name] = 20
hp['dragon'] = 100
hp_max['dragon'] = 100
gob = True
Live = True
drag = True
DropRolls = [1]

def inventory():
    global delay
    if delay == 'y':
        time.sleep(1)
    print('******************')
    for i in invCount:
        print(f"{str(i)}. {inv[i - 1]}")
    print('******************')
    if delay == 'y':
        time.sleep(1)
    if len(inv) == 0:
        print('Your inventory is empty')
        return
    print('Which item would you like to use/equip (Enter Number):')
    if delay == 'y':
        time.sleep(1)
    pick = input()
    if not pick.isdigit() or int(pick) < 1 or int(pick) > len(inv):
        print('Invalid choice')
        return
    item = inv[int(pick) - 1]
    heals = {'LVL 1 HEAL POTION': 3, 'LVL 2 HEAL POTION': 6, 'LVL 3 HEAL POTION': 10}
    if item in heals:
        hp[Name] = hp[Name] + heals[item]
        if hp[Name] > hp_max[Name]:
            hp_max[Name] = hp[Name]
        inv.remove(item)
        invCount.pop()
        print(f'You drink the {item}')
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name])))
    else:
        print(f'** Equipped {item} **')
    

def attack():
    global Live, gob, drag, delay
    power = random.randint(1,20)
    print('You rolled...')
    if delay == 'y':
        time.sleep(1)
    print(power)
    if delay == 'y':
        time.sleep(1)
    if power == 1:
        print('You manage to hit yourself')
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] - 3
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
        if delay == 'y':
            time.sleep(1)
    elif power <= 5:
        print('Ur bad, you miss completely')
        if delay == 'y':
            time.sleep(1)
        print( entity + ' hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity]))) 
        if delay == 'y':
            time.sleep(1)
    elif power <= 10:
        print('you hit him, but he STANDS THERE, UNFAZED')
        if delay == 'y':
            time.sleep(1)
        hp[entity] = hp[entity] - 1
        print( entity + ' hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity]))) 
        if delay == 'y':
            time.sleep(1)
    elif power <= 15:
        print('Eh, you hurt him a bit')
        if delay == 'y':
            time.sleep(1)
        hp[entity] = hp[entity] * 9/10
        print( entity + ' hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity])))  
        if delay == 'y':
            time.sleep(1)
    elif power <= 17:
        print('Nice, you deal a great amount of damage')
        if delay == 'y':
            time.sleep(1)
        hp[entity] = hp[entity] * 2/4
        print( entity + ' hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity]))) 
        if delay == 'y':
            time.sleep(1)
    elif power <= 19:
        print('Good job, he dead')
        if delay == 'y':
            time.sleep(1)
        hp[entity] = hp[entity] * 0
        print( entity + ' hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity]))) 
        if delay == 'y':
            time.sleep(1)
    elif power == 20:
        print('Bro got obliterated, and you somehow heal yourself')
        if delay == 'y':
            time.sleep(1)
        hp[entity] = hp[entity]  * 0
        print( entity + ' hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity]))) 
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] + 10
        if hp[Name] > hp_max[Name]:
            hp_max[Name] = hp[Name]
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
        if delay == 'y':
            time.sleep(1)
    if hp[Name] < 1:
        Live = False
        print('******************')
        print('    You died')
        print('******************')
        if delay == 'y':
            time.sleep(1)

def heal():
    global drag, gob, Live, delay
    healpower = random.randint(1,20)
    print('You rolled...')
    if delay == 'y':
            time.sleep(1)
    print(healpower)
    if delay == 'y':
            time.sleep(1)
    if healpower == 1:
        print('You manage to hurt yourself and heal the enemy')
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] - 3
        hp[entity] = hp[entity] + 10
        if hp[entity] > hp_max[entity]:
            hp_max[entity] = hp[entity]
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
        print(entity +' hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity]))) 
        if delay == 'y':
            time.sleep(1)
    elif healpower <= 5:
        print('Ur bad, you mess up')
        if delay == 'y':
            time.sleep(1)
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name])))
        if delay == 'y':
            time.sleep(1)
    elif healpower <= 10:
        print('L, you gain 1 hp')
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] + 1
        if hp[Name] > hp_max[Name]:
            hp_max[Name] = hp[Name]
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
        if delay == 'y':
            time.sleep(1)
    elif healpower <= 15:
        print('Eh, you heal yourself a bit')
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] + 3
        if hp[Name] > hp_max[Name]:
            hp_max[Name] = hp[Name]
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
        if delay == 'y':
            time.sleep(1)
    elif healpower <= 17:
        print('Nice, you heal yourself a lot')
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] + 6
        if hp[Name] > hp_max[Name]:
            hp_max[Name] = hp[Name]
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name])))
        if delay == 'y':
            time.sleep(1)
    elif healpower <= 19:
        print('You heal yourself phonomanaly')
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] + 10
        if hp[Name] > hp_max[Name]:
            hp_max[Name] = hp[Name]
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
        if delay == 'y':
            time.sleep(1)
    elif healpower == 20:
        print('You heal yourself like a god, and obliterate the opps')
        if delay == 'y':
            time.sleep(1)
        hp[entity] = hp[entity]  * 0
        print( entity + ' hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity]))) 
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] + 30
        if hp[Name] > hp_max[Name]:
            hp_max[Name] = hp[Name]
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
        if delay == 'y':
            time.sleep(1)
    if hp[Name] < 1:
        Live = False
        print('******************')
        print('    You died')
        print('******************')
        if delay == 'y':
            time.sleep(1)
    if gob == True:
        if hp['goblin'] < 1:
            gob = False
            print('**************************')
            print('   The goblin is dead')
            print('**************************')
            if delay == 'y':
                time.sleep(1)
    if drag == True:
        if hp['dragon'] < 1:
            drag = False
            print('**************************')
            print('   The dragon is dead')
            print('**************************')
            if delay == 'y':
                time.sleep(1)

def friend():
    global drag, gob, Live, delay
    print('You attempt to befriend the ' + entity + ', but it stabs you.')
    if delay == 'y':
        time.sleep(1)
    if entity == 'goblin':
        power = random.randint(1,20)
    if entity == 'dragon':
        power = random.randint(10,20)
    print(power)
    if delay == 'y':
        time.sleep(1)
    if power == 1:
        print('He manages to hit himself')
        if delay == 'y':
            time.sleep(1)
        hp[entity] = hp[entity] - 3
        print(entity + 'hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity]))) 
        if delay == 'y':
            time.sleep(1)
    elif power <= 5:
        print('He sells, he missed completely')
        if delay == 'y':
            time.sleep(1)
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
        if delay == 'y':
            time.sleep(1)
    elif power <= 10:
        print('He hits you, but you STAND THERE, UNFAZED')
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] - 1
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
        if delay == 'y':
            time.sleep(1)
    elif power <= 15:
        print('uh oh, he hurts you a bit')
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] * 8/10
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name])))  
        if delay == 'y':
            time.sleep(1)
    elif power <= 19:
        print('Womp womp, he does half of your health')
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] * 2/4
        print( 'Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
        if delay == 'y':
            time.sleep(1)
    elif power <= 20:
        print('YOU JUST GOT COCONUT MAULED')
        if delay == 'y':
            time.sleep(1)
        hp[Name] = hp[Name] * 0
        print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name])))
        if delay == 'y':
            time.sleep(1)
    if hp[Name] < 1:
        Live = False
        print('******************')
        print('    You died')
        print('******************')
        if delay == 'y':
            time.sleep(1)
    if gob == True:
        if hp['goblin'] < 1:
            gob = False
            print('**************************')
            print('   The goblin is dead')
            print('**************************')
            if delay == 'y':
                time.sleep(1)
    if drag == True:
        if hp['dragon'] < 1:
            drag = False
            print('**************************')
            print('   The dragon is dead')
            print('**************************')
            if delay == 'y':
                time.sleep(1)

def Shop():
            global InShop, delay, gold
            while InShop == True:
                print('Shopkeeper: "WOULD YOU LIKE TO VIEW (P)OTIONS, (W)EAPONS, OR GO (E)XIT THE SHOP?" (use caps)')
                shopView = input()
                if delay == 'y':
                    time.sleep(1)
                if shopView in ('E', 'EXIT'):
                    InShop = False
                if shopView in ('W', 'WEAPONS'):
                    wView = True
                    while wView == True: 
                        print('Shopkeeper: "WOULD YOU LIKE TO VIEW (S)WORDS, (M)ACES OR GO (B)ACK?" (use caps)')
                        shopView2 = input()
                        if delay == 'y':
                            time.sleep(1)
                        if delay == 'y':
                            time.sleep(1)
                        if shopView2 == 'S':
                            sView = True
                            print(f'Gold coins: {gold} ')
                            while sView == True:
                                print('1. WOODEN SWORD: $3')
                                print('DAMAGE: * 1.3')
                                print('DURABILITY: 10')
                                if delay == 'y':
                                    time.sleep(1)
                                print('2. IRON SWORD: $5')
                                print('DAMAGE: * 1.5')
                                print('DURABILITY: 20')
                                if delay == 'y':
                                    time.sleep(1)
                                print('3. DIAMOND SWORD: $11')
                                print('DAMAGE: * 2.0')
                                print('DURABILITY: 50')
                                if delay == 'y':
                                    time.sleep(1)
                                hplvl = input()
                                if delay == 'y':
                                    time.sleep(1)
                                if hplvl == '1':
                                    if gold - 3 >= 0:
                                        gold -= 3
                                        print('*** one WOODEN SWORD added to inventory ***')
                                        inv.append('WOODEN SWORD')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                if hplvl == '2':
                                    if gold - 5 >= 0:
                                        gold -= 5
                                        print('*** one IRON SWORD added to inventory ***')
                                        inv.append('IRON SWORD')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                if hplvl == '3':
                                    if gold - 11 >= 0:
                                        gold -= 11
                                        print('*** one DIAMOND SWORD added to inventory ***')
                                        inv.append('DIAMOND SWORD')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                sView = False
                        if shopView2 == 'M':
                            mView = True
                            print(f'Gold coins: {gold} ')
                            while mView == True:
                                print('1. WOODEN MACE: $5')
                                print('DAMAGE: * 1.5')
                                print('DURABILITY: 5')
                                if delay == 'y':
                                    time.sleep(1)
                                print('2. IRON MACE: $8')
                                print('DAMAGE: * 1.9')
                                print('DURABILITY: 10')
                                if delay == 'y':
                                    time.sleep(1)
                                print('3. DIAMOND MACE: $12')
                                print('DAMAGE: * 2.4')
                                print('DURABILITY: 20')
                                if delay == 'y':
                                    time.sleep(1)
                                hplvl = input()
                                if delay == 'y':
                                    time.sleep(1)
                                if hplvl == '1':
                                    if gold - 5 >= 0:
                                        gold -= 5
                                        print('*** one WOODEN MACE added to inventory ***')
                                        inv.append('WOODEN MACE')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                if hplvl == '2':
                                    if gold - 8 >= 0:
                                        gold -= 8
                                        print('*** one IRON MACE added to inventory ***')
                                        inv.append('IRON MACE')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                if hplvl == '3' :
                                    if gold - 12 >= 0:
                                        gold -= 12
                                        print('*** one DIAMOND MACE added to inventory ***')
                                        inv.append('DIAMOND MACE')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                mView = False
                        wView = False
                if shopView in ('P', 'POTIONS'):
                    pView = True
                    while pView == True:
                        print('Shopkeeper: "WOULD YOU LIKE TO VIEW (H)EAL POTIONS OR (S)TRENGTH POTIONS?" (use caps)')
                        shopView2 = input()
                        if delay == 'y':
                            time.sleep(1)
                        if delay == 'y':
                            time.sleep(1)
                        if shopView2 == 'H':
                            hView = True
                            print(f'Gold coins: {gold} ')
                            while hView == True:
                                print('1. LVL 1 HEAL POTION: $1')
                                print('+ 3 HP')
                                if delay == 'y':
                                    time.sleep(1)
                                print('2. LVL 2 HEAL POTION: $3')
                                print('+ 6 HP')
                                if delay == 'y':
                                    time.sleep(1)
                                print('3. LVL 3 HEAL POTION: $5')
                                print('+ 10 HP')
                                if delay == 'y':
                                    time.sleep(1)
                                hplvl = input()
                                if delay == 'y':
                                    time.sleep(1)
                                if hplvl == '1':
                                    if gold - 1 >= 0:
                                        gold -= 1
                                        print('*** one LVL 1 HEAL POTION added to inventory ***')
                                        inv.append('LVL 1 HEAL POTION')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                if hplvl == '2':
                                    if gold - 3 >= 0:
                                        gold -= 3
                                        print('*** one LVL 2 HEAL POTION added to inventory ***')
                                        inv.append('LVL 2 HEAL POTION')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                if hplvl == '3':
                                    if gold - 5 >= 0:
                                        gold -= 5
                                        print('*** one LVL 3 HEAL POTION added to inventory ***')
                                        inv.append('LVL 3 HEAL POTION')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                hView = False
                        if shopView2 == 'S':
                            spView = True
                            print(f'Gold coins: {gold} ')
                            while spView == True:
                                print('1. LVL 1 STRENGTH POTION: $1')
                                print('DAMAGE: * 1.1')
                                print('DURATION: 5 TURNS')
                                if delay == 'y':
                                    time.sleep(1)
                                print('2. LVL 2 STRENGTH POTION: $3')
                                print('DAMAGE: * 1.3')
                                print('DURATION: 5 TURNS')
                                if delay == 'y':
                                    time.sleep(1)
                                print('3. LVL 3 STRENGTH POTION: $5')
                                print('DAMAGE: * 1.5')
                                print('DURATION: 5 TURNS')
                                if delay == 'y':
                                    time.sleep(1)
                                hplvl = input()
                                if delay == 'y':
                                    time.sleep(1)
                                if hplvl == '1':
                                    if gold - 1 >= 0:
                                        gold -= 1
                                        print('*** one LVL 1 STRENGTH POTION added to inventory ***')
                                        inv.append('LVL 1 STRENGTH POTION')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                if hplvl == '2':
                                    if gold - 3 >= 0:
                                        gold -= 3
                                        print('*** one LVL 2 STRENGTH POTION added to inventory ***')
                                        inv.append('LVL 2 STRENGTH POTION')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                if hplvl == '3':
                                    if gold - 5 >= 0:
                                        gold -= 5
                                        print('*** one LVL 3 STRENGTH POTION added to inventory ***')
                                        inv.append('LVL 3 STRENGTH POTION')
                                        invCount.append(len(inv))
                                        if delay == 'y':
                                            time.sleep(1)
                                    else:
                                        print('Insufficient Gold')
                                        if delay == 'y':
                                            time.sleep(1)
                                spView = False
                        pView = False

print('You encounter a goblin, you can either attack, befriend it, or heal')
if delay == 'y':
    time.sleep(1)
entity = 'goblin'
while hp[entity] > 0 and hp[Name] > 0 and Live == True and gob == True:
    print('1. Attack 2. Befriend 3. Heal 4. Inventory')
    if delay == 'y':
        time.sleep(1)
    choice = input()
    if choice == 'inventory' or choice == 'Inventory' or choice == 'Inv' or choice == 'inv' or choice == '4':
        inventory()
    if choice == 'attack' or choice == 'Attack' or choice == '1':
        attack()
    if choice == 'heal' or choice == 'Heal' or choice == '3':
        heal()
    if choice == 'befriend' or choice == 'Befriend' or choice == '2':
        friend()
    if gob == True:
        if hp['goblin'] >= 1:
            if entity == 'goblin':
                print('The goblin tries to stab you')
                if delay == 'y':
                    time.sleep(1)
                print('The Goblin rolls...')
                if delay == 'y':
                    time.sleep(1)
                power = int(random.randint(1,20))
                print(power)
                if delay == 'y':
                    time.sleep(1)
            if power == 1:
                print('He manages to hit himself')
                if delay == 'y':
                    time.sleep(1)
                hp[entity] = hp[entity] - 3
                print(entity + ' hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity]))) 
                if delay == 'y':
                    time.sleep(1)
            elif power <= 5:
                print('He sells, he missed completely')
                if delay == 'y':
                    time.sleep(1)
                print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
                if delay == 'y':
                    time.sleep(1)
            elif power <= 10:
                print('He hits you, but you STAND THERE, UNFAZED')
                if delay == 'y':
                    time.sleep(1)
                hp[Name] = hp[Name] - 1
                print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
                if delay == 'y':
                    time.sleep(1)
            elif power <= 15:
                print('uh oh, he hurts you a bit')
                if delay == 'y':
                    time.sleep(1)
                hp[Name] = hp[Name] * 8/10
                print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name])))  
                if delay == 'y':
                    time.sleep(1)
            elif power <= 19:
                print('Womp womp, he does half of your health')
                if delay == 'y':
                    time.sleep(1)
                hp[Name] = hp[Name] * 2/4
                print( 'Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
                if delay == 'y':
                    time.sleep(1)
            elif power <= 20:
                print('YOU JUST GOT COCONUT MAULED')
                if delay == 'y':
                    time.sleep(1)
                hp[Name] = hp[Name] * 0
                print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name])))
                if delay == 'y':
                    time.sleep(1)
            if hp[Name] < 1:
                Live = False
                print('******************')
                print('    You died')
                print('******************')
                if delay == 'y':
                    time.sleep(1)
        if hp['goblin'] < 1:
            gob = False
            print('**************************')
            print('   The goblin is dead')
            print('**************************')
            time.sleep(1)
            for i in DropRolls:
                    DropNum = random.randint(1, 100) 
                    if ItemDrop != constants.Helmet.LEATHER_CAP.value:  
                        if DropNum <= 40:
                            ItemDrop = constants.Helmet.LEATHER_CAP.value
                            DropRarity = 'a Common'
                    if ItemDrop != constants.Chestplate.LEATHER_TUNIC.value:  
                        if DropNum > 40 and DropNum < 60:
                            ItemDrop = constants.Chestplate.LEATHER_TUNIC.value
                            DropRarity = 'an Uncommon'
                    elif DropNum >= 60 and DropNum < 95:
                        ItemDrop = None
                    if ItemDrop != constants.Weapon.GREAT_DAGGER.value:  
                        if DropNum >= 95:
                            ItemDrop = constants.Weapon.GREAT_DAGGER.value
                            DropRarity = 'a LEGENDARY'
                    if ItemDrop != int and ItemDrop != None:
                        if DropRarity == 'a LEGENDARY':
                            print('')
                            print('***********************************')
                            print(f'LEGENDARY ITEM DROP: {ItemDrop}')
                            print('***********************************')
                        if input(f'You recieved {DropRarity} {ItemDrop}, would you like to equip it (y/n): ') == "y":
                            print(f'** Equipped {ItemDrop} **')
                        inv.append(ItemDrop)
                        invCount.append(len(inv))
                    if delay == 'y':
                        time.sleep(1)
            if drag == True:
                if hp['dragon'] < 1:
                    drag = False
                    print('**************************')
                    print('   The dragon is dead')
                    print('**************************')
                    if delay == 'y':
                        time.sleep(1)
        power = 0
if Live == False:
    print('L, ur bad')
    if delay == 'y':
        time.sleep(1)
else:
    print(f'You find {found} gold coins, would you like to take them? (y/n)')
    take = input()
    if delay == 'y':
        time.sleep(1)
    if take == 'y':
        print('You now have ' + str((gold + found)) + ' gold'  )
        gold = gold + found
        if delay == 'y':
            time.sleep(1)
    print('Good job defeating the goblin, you advance closer to the castle of riches')
    if delay == 'y':
        time.sleep(1)
    print('You encounter a dragon, you can either attack, befriend it, or heal')
    if delay == 'y':
        time.sleep(1)
    entity = 'dragon'
    while hp[entity] > 0 and hp[Name] > 0 and Live == True and drag == True:
        print('1. Attack 2. Befriend 3. Heal 4. Inventory')
        if delay == 'y':
            time.sleep(1)
        choice = input()
        if choice == 'inventory' or choice == 'Inventory' or choice == 'Inv' or choice == 'inv' or choice == '4':
            inventory()
        if choice == 'attack' or choice == 'Attack' or choice == '1':
            attack()
        if choice == 'heal' or choice == 'Heal' or choice == '3':
            heal()
        if choice == 'befriend' or choice == 'Befriend' or choice == 'friend' or choice == 'Friend' or choice == '2':
            friend()
        if drag == True:
            if hp['dragon'] >= 1:
                if entity == 'dragon':
                    print('The dragon uses fireball')
                    if delay == 'y':
                        time.sleep(1)
                    print('The dragon rolls...')
                    if delay == 'y':
                        time.sleep(1)
                    power = random.randint(10,20)
                    print(power)
                    if delay == 'y':
                        time.sleep(1)
                if power == 1:
                    print('He manages to hit himself')
                    if delay == 'y':
                        time.sleep(1)
                    hp[entity] = hp[entity] - 3
                    print(entity + ' hp = ' + str(int(hp[entity])) + '/' + str(int(hp_max[entity]))) 
                    if delay == 'y':
                        time.sleep(1)
                elif power <= 5:
                    print('He sells, he missed completely')
                    if delay == 'y':
                        time.sleep(1)
                    print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
                    if delay == 'y':
                        time.sleep(1)
                elif power <= 10:
                    print('He hits you, but you STAND THERE, UNFAZED')
                    if delay == 'y':
                        time.sleep(1)
                    hp[Name] = hp[Name] - 1
                    print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
                    if delay == 'y':
                        time.sleep(1)
                elif power <= 15:
                    print('uh oh, he hurts you a bit')
                    if delay == 'y':
                        time.sleep(1)
                    hp[Name] = hp[Name] * 8/10
                    print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name])))  
                    if delay == 'y':
                        time.sleep(1)
                elif power <= 19:
                    print('Womp womp, he does half of your health')
                    if delay == 'y':
                        time.sleep(1)
                    hp[Name] = hp[Name] * 2/4
                    print( 'Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name]))) 
                    if delay == 'y':
                        time.sleep(1)
                elif power == 20:
                    print('YOU JUST GOT COCONUT MAULED')
                    if delay == 'y':
                        time.sleep(1)
                    hp[Name] = hp[Name] * 0
                    print('Your hp = ' + str(int(hp[Name])) + '/' + str(int(hp_max[Name])))
                    if delay == 'y':
                        time.sleep(1)
                if hp[Name] < 1:
                    Live = False
                    print('******************')
                    print('    You died')
                    print('******************')
                    if delay == 'y':
                        time.sleep(1)
            if drag == True:
                if hp['dragon'] < 1:
                    drag = False
                    print('**************************')
                    print('   The dragon is dead')
                    print('**************************')
                    if delay == 'y':
                        time.sleep(1)
                    for i in DropRolls:
                        DropNum = random.randint(1, 100)
                        if ItemDrop != constants.Helmet.FIREFORGED_HELEMET.value:  
                            if DropNum <= 40:
                                ItemDrop = constants.Helmet.FIREFORGED_HELEMET.value
                                DropRarity = 'a Common'
                        if ItemDrop != constants.Chestplate.FIREFORGED_CHESTPLATE.value:  
                            if DropNum > 40 and DropNum < 60:
                                ItemDrop = constants.Chestplate.FIREFORGED_CHESTPLATE.value
                                DropRarity = 'an Uncommon'
                        elif DropNum >= 60 and DropNum < 95:
                            ItemDrop = None
                        if ItemDrop != constants.Weapon.CHARRED_GREATSWORD.value:  
                            if DropNum >= 95:
                                ItemDrop = constants.Weapon.CHARRED_GREATSWORD.value
                                DropRarity = 'a LEGENDARY'
                        if ItemDrop != int and ItemDrop != None:
                            if DropRarity == 'a LEGENDARY':
                                print('')
                                print('***********************************')
                                print(f'LEGENDARY ITEM DROP: {ItemDrop}')
                                print('***********************************')
                            if input(f'You recieved {DropRarity} {ItemDrop}, would you like to equip it (y/n): ') == "y":
                                print(f'** Equipped {ItemDrop} **')
                            inv.append(ItemDrop)
                            invCount.append(len(inv))
                        if delay == 'y':
                            time.sleep(1)
            power = 0

if drag == False:
    found = int(random.randint(2,6))
    print(f'You find {found} gold coins, would you like to take them? (y/n)')
    take = input()
    if delay == 'y':
        time.sleep(1)
    if take == 'y':
        print('You now have ' + str((gold + found)) + ' gold'  )
        gold = gold + found
        if delay == 'y':
            time.sleep(1)
    print(f'congrajulations {Name}, you have claimed the castle of riches as your own, and now rule the dragons')
    if delay == 'y':
        time.sleep(1)
    print('You meet a shopkeeper, and he sells swords, and potion of all sorts!')
    if delay == 'y':
        time.sleep(1)
    print('Would you like to talk to him? (y/n)')
    shop = input()
    if delay == 'y':
        time.sleep(1)
    if shop == 'y':
        print('Shopkeeper: Greetings traveler, welcome to my shop of many amenities. What lies in your intrest today?')
        time.sleep(1)
        InShop =True
        Shop()
        
