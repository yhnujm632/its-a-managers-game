import sys 
import random
import name_gen
import journalism
import time

luka = " ";
clown_brown = " ";
tradeyn = "t"
listofteams = ['Matthews', 'Cubby Bears', 'Alligators', 'Money Makers', 'Generals', 'Tigers', 'Sports Team', 'Pythons', 'Tynker Team', 'Color', 'Whales', 'Barons', 'Investors', 'Lawyers']
pickorplayer = 0;
capital = " ";
loop = 1;
doom = "false";
opposteam = "0";
gamesnumber = 0;
tradeplayer = ['hi'];
player1listofvalues = [];
player2listofvalues = [];
player3listofvalues = [];
player4listofvalues = [];
player5listofvalues = [];
player6listofvalues = [];
player7listofvalues = [];
player8listofvalues = [];
player9listofvalues = [];
player10listofvalues = [];
player11listofvalues = [];
drafted1 = [];
drafted2 = [];
draft1first = "Matthew";
draft1last = "Mampuzha";
draft1rating = 120;
draft2first = "Matthew";
draft2last = "Mampuzha";
draft2rating = 120;
draft3first = "Matthew";
draft3last = "Mampuzha";
draft3rating = 120;
draft4first = "Matthew";
draft4last = "Mampuzha";
draft4rating = 120;
player1 = " ";
player2 = " ";
player3 = " ";
overallrating = 0;
schedule = [];
game = 0;
odds = 0;
outcome = 0;
wins = 0;
losses = 0;
ties = 0;
seed = 0;
sources = ['Detroit Free Press', 'USA Today', 'Minneapolis StarTribune', 'New York Times', 'The Washington Post', 'ESPN', 'FOX Sports', 'Yahoo! Sports']
playofffinish = " ";
playoffs = " ";
rosternum = 3;
draftpicksnum = 2;
previouslydrafted = "0";
pickorplayer = 0;
teamnumber = random.randint(0, 13)
team = listofteams[teamnumber]

__author__ = "Matthew Mampuzha"
__copyright__ = "Copyright © February 11-19 2022"
__license__ = "Free To Play"
__version__ = "1.0"

print(__copyright__ + " " + __author__ + ". " + __license__ + ", Version " + __version__ + ". Only licensable and/or useable with permission. \n \n \n \n")

def tradingfour():
    global capital;
    global player1listofvalues;
    global player2listofvalues;
    global player3listofvalues;
    global player4listofvalues;
    global player5listofvalues;
    global player6listofvalues;
    global player7listofvalues;
    global player8listofvalues;
    global player9listofvalues;
    global player10listofvalues;
    global player11listofvalues;
    global tradeplayer;
    global pickorplayer;
    global capital;
    global tradeyn;
    global rosternum;
    global draftpicksnum;
    global player1;
    global player2;
    global player3;
    global team;
    global overallrating;
    global clown_brown;
    
    capital = input("Who/what would you like to trade? Press 1 to trade the first player listed on your roster, 2 for the second, 3 for the third, 4 for the fourth player, 5 for a draft pick, and 6 for back. ")
    if not capital == 6:
        capital = int(capital);
        if capital < 5:
            if capital == 1:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player1listofvalues[2] - 15
                    thee = player1listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player1listofvalues[0] + " " + player1listofvalues[1] + ", " + str(player1listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player1listofvalues[:] = []
                        player1listofvalues.append(tt);
                        player1listofvalues.append(ttt);
                        player1listofvalues.append(appearance);
                        player1 = tt + " " + ttt;
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 2:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player2listofvalues[2] - 15
                    thee = player2listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if not clown_brown == "true":
                        tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player2listofvalues[0] + " " + player2listofvalues[1] + ", " + str(player2listofvalues[2]) + " Rating (y/n) ")
                        if not tradeyn == "n":
                            if not clown_brown == "true":
                                print("You traded for a player!")
                                player2listofvalues[:] = []
                                player2listofvalues.append(tt);
                                player2listofvalues.append(ttt);
                                player2listofvalues.append(appearance);
                                player2 = tt + " " + ttt;
                                overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2];
                                overallrating = round(overallrating / rosternum);
                    else:
                        print("\nSorry, you can't trade De Clown Brown. \n")
            elif capital == 3:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player3listofvalues[2] - 15
                    thee = player3listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player3listofvalues[0] + " " + player3listofvalues[1] + ", " + str(player3listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player3listofvalues[:] = []
                        player3listofvalues.append(tt);
                        player3listofvalues.append(ttt);
                        player3listofvalues.append(appearance);
                        player3 = tt + " " + ttt;
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            else:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player4listofvalues[2] - 15
                    thee = player4listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player4listofvalues[0] + " " + player4listofvalues[1] + ", " + str(player4listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player4listofvalues[:] = []
                        player4listofvalues.append(tt);
                        player4listofvalues.append(ttt);
                        player4listofvalues.append(appearance);
                        player4 = tt + " " + ttt;
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2];
                        overallrating = round(overallrating / rosternum);
                        
def tradingfive():
    global capital;
    global player1listofvalues;
    global player2listofvalues;
    global player3listofvalues;
    global player4listofvalues;
    global player5listofvalues;
    global player6listofvalues;
    global player7listofvalues;
    global player8listofvalues;
    global player9listofvalues;
    global player10listofvalues;
    global player11listofvalues;
    global tradeplayer;
    global pickorplayer;
    global capital;
    global tradeyn;
    global rosternum;
    global draftpicksnum;
    global player1;
    global player2;
    global player3;
    global team;
    global overallrating;
    
    capital = input("Who/what would you like to trade? Press 1 to trade the first player listed on your roster, 2 for the second, 3 for the third, 4 for the fourth player, 5 for the fifth, and 6 for back. ")
    if not capital == 6:
        capital = int(capital);
        if capital <= 5:
            if capital == 1:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player1listofvalues[2] - 15
                    thee = player1listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player1listofvalues[0] + " " + player1listofvalues[1] + ", " + str(player1listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player1listofvalues[:] = []
                        player1listofvalues.append(tt);
                        player1listofvalues.append(ttt);
                        player1listofvalues.append(appearance);
                        player1 = tt + " " + ttt;
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 2:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player2listofvalues[2] - 15
                    thee = player2listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    if not clown_brown == "true":
                        tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player2listofvalues[0] + " " + player2listofvalues[1] + ", " + str(player2listofvalues[2]) + " Rating (y/n) ")
                        if not tradeyn == "n":
                            if not clown_brown == "true":
                                print("You traded for a player!")
                                player2listofvalues[:] = []
                                player2listofvalues.append(tt);
                                player2listofvalues.append(ttt);
                                player2listofvalues.append(appearance);
                                player2 = tt + " " + ttt;
                                overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2];
                                overallrating = round(overallrating / rosternum);
                    else:
                        print("\nSorry, you can't trade De Clown Brown. \n")
            elif capital == 3:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player3listofvalues[2] - 15
                    thee = player3listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player3listofvalues[0] + " " + player3listofvalues[1] + ", " + str(player3listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player3listofvalues[:] = []
                        player3listofvalues.append(tt);
                        player3listofvalues.append(ttt);
                        player3listofvalues.append(appearance);
                        player3 = tt + " " + ttt;
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 4:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player4listofvalues[2] - 15
                    thee = player4listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player4listofvalues[0] + " " + player4listofvalues[1] + ", " + str(player4listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player4listofvalues[:] = []
                        player4listofvalues.append(tt);
                        player4listofvalues.append(ttt);
                        player4listofvalues.append(appearance);
                        player4 = tt + " " + ttt;
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            else:
                tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                ttt = name_gen.listoflastnames[random.randint(0, 20)]
                the = player5listofvalues[2] - 15
                thee = player5listofvalues[2] + 15
                appearance = random.randint(the, thee);
                if appearance <= 0:
                    appearance = appearance - 1;
                    appearance = appearance * -1
                appearance2 = round(appearance / 10)
                otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if luka == "true":
                    tt = "Luka";
                    ttt = "Doncic";
                if appearance <= 0:
                    appearance = appearance - 1
                    appearance = appearance * -1
                elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player5listofvalues[0] + " " + player5listofvalues[1] + ", " + str(player5listofvalues[2]) + " Rating (y/n) ")
                if not tradeyn == "n":
                    print("You traded for a player!")
                    player5listofvalues[:] = []
                    player5listofvalues.append(tt);
                    player5listofvalues.append(ttt);
                    player5listofvalues.append(appearance);
                    player5 = tt + " " + ttt;
                    overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                    overallrating = round(overallrating / rosternum);
                    
def tradingseven():
    global capital;
    global player1listofvalues;
    global player2listofvalues;
    global player3listofvalues;
    global player4listofvalues;
    global player5listofvalues;
    global player6listofvalues;
    global player7listofvalues;
    global player8listofvalues;
    global player9listofvalues;
    global player10listofvalues;
    global player11listofvalues;
    global tradeplayer;
    global pickorplayer;
    global capital;
    global tradeyn;
    global rosternum;
    global draftpicksnum;
    global player1;
    global player2;
    global player3;
    global team;
    global overallrating;
    
    capital = input("Who/what would you like to trade? Press 1 to trade the first player listed on your roster, 2 for the second, 3 for the third, 4 for the fourth player, 5 for the fifth, 6 for the sixth, 7 for the seventh, and 8 for back. ")
    if not capital == 8:
        capital = int(capital);
        if capital <= 7:
            if capital == 1:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player1listofvalues[2] - 15
                    thee = player1listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player1listofvalues[0] + " " + player1listofvalues[1] + ", " + str(player1listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player1listofvalues[:] = []
                        player1listofvalues.append(tt);
                        player1listofvalues.append(ttt);
                        player1listofvalues.append(appearance);
                        player1 = tt + " " + ttt;
                        if rosternum == 5:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                        elif rosternum == 7:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 2:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player2listofvalues[2] - 15
                    thee = player2listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    if not clown_brown == "true":
                        tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player2listofvalues[0] + " " + player2listofvalues[1] + ", " + str(player2listofvalues[2]) + " Rating (y/n) ")
                        if not tradeyn == "n":
                            if not clown_brown == "true":
                                print("You traded for a player!")
                                player2listofvalues[:] = []
                                player2listofvalues.append(tt);
                                player2listofvalues.append(ttt);
                                player2listofvalues.append(appearance);
                                player2 = tt + " " + ttt;
                                if rosternum == 5:
                                    overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                                elif rosternum == 7:
                                    overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                                overallrating = round(overallrating / rosternum);
                    else:
                        print("\nSorry, you can't trade De Clown Brown. \n")
            elif capital == 3:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player3listofvalues[2] - 15
                    thee = player3listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player3listofvalues[0] + " " + player3listofvalues[1] + ", " + str(player3listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player3listofvalues[:] = []
                        player3listofvalues.append(tt);
                        player3listofvalues.append(ttt);
                        player3listofvalues.append(appearance);
                        player3 = tt + " " + ttt;
                        if rosternum == 5:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                        elif rosternum == 7:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 4:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player4listofvalues[2] - 15
                    thee = player4listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player4listofvalues[0] + " " + player4listofvalues[1] + ", " + str(player4listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player4listofvalues[:] = []
                        player4listofvalues.append(tt);
                        player4listofvalues.append(ttt);
                        player4listofvalues.append(appearance);
                        player4 = tt + " " + ttt;
                        if rosternum == 5:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                        elif rosternum == 7:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 5:
                tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                ttt = name_gen.listoflastnames[random.randint(0, 20)]
                the = player5listofvalues[2] - 15
                thee = player5listofvalues[2] + 15
                appearance = random.randint(the, thee);
                if appearance <= 0:
                    appearance = appearance - 1;
                    appearance = appearance * -1
                appearance2 = round(appearance / 10)
                otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if luka == "true":
                    tt = "Luka";
                    ttt = "Doncic";
                if appearance <= 0:
                    appearance = appearance - 1
                    appearance = appearance * -1
                elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player5listofvalues[0] + " " + player5listofvalues[1] + ", " + str(player5listofvalues[2]) + " Rating (y/n) ")
                if not tradeyn == "n":
                    print("You traded for a player!")
                    player5listofvalues[:] = []
                    player5listofvalues.append(tt);
                    player5listofvalues.append(ttt);
                    player5listofvalues.append(appearance);
                    player5 = tt + " " + ttt;
                    if rosternum == 5:
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                    elif rosternum == 7:
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                    overallrating = round(overallrating / rosternum);
            elif capital == 6:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player6listofvalues[2] - 15
                    thee = player6listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player6listofvalues[0] + " " + player6listofvalues[1] + ", " + str(player6listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player6listofvalues[:] = []
                        player6listofvalues.append(tt);
                        player6listofvalues.append(ttt);
                        player6listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 7:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player7listofvalues[2] - 15
                    thee = player7listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player7listofvalues[0] + " " + player7listofvalues[1] + ", " + str(player7listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player7listofvalues[:] = []
                        player7listofvalues.append(tt);
                        player7listofvalues.append(ttt);
                        player7listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                        overallrating = round(overallrating / rosternum);
                        
def tradingnine():
    global capital;
    global player1listofvalues;
    global player2listofvalues;
    global player3listofvalues;
    global player4listofvalues;
    global player5listofvalues;
    global player6listofvalues;
    global player7listofvalues;
    global player8listofvalues;
    global player9listofvalues;
    global player10listofvalues;
    global player11listofvalues;
    global tradeplayer;
    global pickorplayer;
    global capital;
    global tradeyn;
    global rosternum;
    global draftpicksnum;
    global player1;
    global player2;
    global player3;
    global team;
    global overallrating;
    
    capital = input("Who/what would you like to trade? Press 1 to trade the first player listed on your roster, 2 for the second, 3 for the third, 4 for the fourth player, 5 for the fifth, 6 for the sixth, 7 for the seventh, and 8 for the eighth, 9 for the ninth, and 10 for back. ")
    if not capital == 10:
        capital = int(capital);
        if capital <= 9:
            if capital == 1:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player1listofvalues[2] - 15
                    thee = player1listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player1listofvalues[0] + " " + player1listofvalues[1] + ", " + str(player1listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player1listofvalues[:] = []
                        player1listofvalues.append(tt);
                        player1listofvalues.append(ttt);
                        player1listofvalues.append(appearance);
                        player1 = tt + " " + ttt;
                        if rosternum == 5:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                        elif rosternum == 7:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                        elif rosternum == 9:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 2:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player2listofvalues[2] - 15
                    thee = player2listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    if not clown_brown == "true":
                        tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player2listofvalues[0] + " " + player2listofvalues[1] + ", " + str(player2listofvalues[2]) + " Rating (y/n) ")
                        if not tradeyn == "n":
                            if not clown_brown == "true":
                                print("You traded for a player!")
                                player2listofvalues[:] = []
                                player2listofvalues.append(tt);
                                player2listofvalues.append(ttt);
                                player2listofvalues.append(appearance);
                                player2 = tt + " " + ttt;
                                if rosternum == 5:
                                    overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                                elif rosternum == 7:
                                    overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                                elif rosternum == 9:
                                    overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2];
                                overallrating = round(overallrating / rosternum);
                    else:
                        print("\nSorry, you can't trade De Clown Brown. \n")
            elif capital == 3:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player3listofvalues[2] - 15
                    thee = player3listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player3listofvalues[0] + " " + player3listofvalues[1] + ", " + str(player3listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player3listofvalues[:] = []
                        player3listofvalues.append(tt);
                        player3listofvalues.append(ttt);
                        player3listofvalues.append(appearance);
                        player3 = tt + " " + ttt;
                        if rosternum == 5:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                        elif rosternum == 7:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                        elif rosternum == 9:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 4:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player4listofvalues[2] - 15
                    thee = player4listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player4listofvalues[0] + " " + player4listofvalues[1] + ", " + str(player4listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player4listofvalues[:] = []
                        player4listofvalues.append(tt);
                        player4listofvalues.append(ttt);
                        player4listofvalues.append(appearance);
                        player4 = tt + " " + ttt;
                        if rosternum == 5:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                        elif rosternum == 7:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                        elif rosternum == 9:
                            overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 5:
                tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                ttt = name_gen.listoflastnames[random.randint(0, 20)]
                the = player5listofvalues[2] - 15
                thee = player5listofvalues[2] + 15
                appearance = random.randint(the, thee);
                if appearance <= 0:
                    appearance = appearance - 1;
                    appearance = appearance * -1
                appearance2 = round(appearance / 10)
                otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if luka == "true":
                    tt = "Luka";
                    ttt = "Doncic";
                if appearance <= 0:
                    appearance = appearance - 1
                    appearance = appearance * -1
                elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player5listofvalues[0] + " " + player5listofvalues[1] + ", " + str(player5listofvalues[2]) + " Rating (y/n) ")
                if not tradeyn == "n":
                    print("You traded for a player!")
                    player5listofvalues[:] = []
                    player5listofvalues.append(tt);
                    player5listofvalues.append(ttt);
                    player5listofvalues.append(appearance);
                    player5 = tt + " " + ttt;
                    if rosternum == 5:
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
                    elif rosternum == 7:
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
                    elif rosternum == 9:
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2];
                    overallrating = round(overallrating / rosternum);
            elif capital == 6:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player6listofvalues[2] - 15
                    thee = player6listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player6listofvalues[0] + " " + player6listofvalues[1] + ", " + str(player6listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player6listofvalues[:] = []
                        player6listofvalues.append(tt);
                        player6listofvalues.append(ttt);
                        player6listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 7:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player7listofvalues[2] - 15
                    thee = player7listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player7listofvalues[0] + " " + player7listofvalues[1] + ", " + str(player7listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player7listofvalues[:] = []
                        player7listofvalues.append(tt);
                        player7listofvalues.append(ttt);
                        player7listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 8:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player8listofvalues[2] - 15
                    thee = player8listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player8listofvalues[0] + " " + player8listofvalues[1] + ", " + str(player8listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player8listofvalues[:] = []
                        player8listofvalues.append(tt);
                        player8listofvalues.append(ttt);
                        player8listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 9:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player9listofvalues[2] - 15
                    thee = player9listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player9listofvalues[0] + " " + player9listofvalues[1] + ", " + str(player9listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player9listofvalues[:] = []
                        player9listofvalues.append(tt);
                        player9listofvalues.append(ttt);
                        player9listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2];
                        overallrating = round(overallrating / rosternum);

def tradingeleven():
    global capital;
    global player1listofvalues;
    global player2listofvalues;
    global player3listofvalues;
    global player4listofvalues;
    global player5listofvalues;
    global player6listofvalues;
    global player7listofvalues;
    global player8listofvalues;
    global player9listofvalues;
    global player10listofvalues;
    global player11listofvalues;
    global tradeplayer;
    global pickorplayer;
    global capital;
    global tradeyn;
    global rosternum;
    global draftpicksnum;
    global player1;
    global player2;
    global player3;
    global team;
    global overallrating;
    
    capital = input("Who/what would you like to trade? Press 1 to trade the first player listed on your roster, 2 for the second, 3 for the third, 4 for the fourth player, 5 for the fifth, 6 for the sixth, 7 for the seventh, and 8 for the eighth, 9 for the ninth, 10 for the tenth, 11 for the eleventh, and 12 for back. ")
    if not capital == 12:
        capital = int(capital);
        if capital <= 11:
            if capital == 1:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player1listofvalues[2] - 15
                    thee = player1listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player1listofvalues[0] + " " + player1listofvalues[1] + ", " + str(player1listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player1listofvalues[:] = []
                        player1listofvalues.append(tt);
                        player1listofvalues.append(ttt);
                        player1listofvalues.append(appearance);
                        player1 = tt + " " + ttt;
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 2:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player2listofvalues[2] - 15
                    thee = player2listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    if not clown_brown == "true":
                        tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player2listofvalues[0] + " " + player2listofvalues[1] + ", " + str(player2listofvalues[2]) + " Rating (y/n) ")
                        if not tradeyn == "n":
                            if not clown_brown == "true":
                                print("You traded for a player!")
                                player2listofvalues[:] = []
                                player2listofvalues.append(tt);
                                player2listofvalues.append(ttt);
                                player2listofvalues.append(appearance);
                                player2 = tt + " " + ttt;
                                overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                                overallrating = round(overallrating / rosternum);
                    else:
                        print("\nSorry, you can't trade De Clown Brown. \n")
            elif capital == 3:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player3listofvalues[2] - 15
                    thee = player3listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player3listofvalues[0] + " " + player3listofvalues[1] + ", " + str(player3listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player3listofvalues[:] = []
                        player3listofvalues.append(tt);
                        player3listofvalues.append(ttt);
                        player3listofvalues.append(appearance);
                        player3 = tt + " " + ttt;
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 4:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player4listofvalues[2] - 15
                    thee = player4listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player4listofvalues[0] + " " + player4listofvalues[1] + ", " + str(player4listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player4listofvalues[:] = []
                        player4listofvalues.append(tt);
                        player4listofvalues.append(ttt);
                        player4listofvalues.append(appearance);
                        player4 = tt + " " + ttt;
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 5:
                tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                ttt = name_gen.listoflastnames[random.randint(0, 20)]
                the = player5listofvalues[2] - 15
                thee = player5listofvalues[2] + 15
                appearance = random.randint(the, thee);
                if appearance <= 0:
                    appearance = appearance - 1;
                    appearance = appearance * -1
                appearance2 = round(appearance / 10)
                otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if otroteam == team:
                    otroteam = listofteams[random.randint(0, 13)]
                if luka == "true":
                    tt = "Luka";
                    ttt = "Doncic";
                if appearance <= 0:
                    appearance = appearance - 1
                    appearance = appearance * -1
                elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player5listofvalues[0] + " " + player5listofvalues[1] + ", " + str(player5listofvalues[2]) + " Rating (y/n) ")
                if not tradeyn == "n":
                    print("You traded for a player!")
                    player5listofvalues[:] = []
                    player5listofvalues.append(tt);
                    player5listofvalues.append(ttt);
                    player5listofvalues.append(appearance);
                    player5 = tt + " " + ttt;
                    overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                    overallrating = round(overallrating / rosternum);
            elif capital == 6:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player6listofvalues[2] - 15
                    thee = player6listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player6listofvalues[0] + " " + player6listofvalues[1] + ", " + str(player6listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player6listofvalues[:] = []
                        player6listofvalues.append(tt);
                        player6listofvalues.append(ttt);
                        player6listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 7:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player7listofvalues[2] - 15
                    thee = player7listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player7listofvalues[0] + " " + player7listofvalues[1] + ", " + str(player7listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player7listofvalues[:] = []
                        player7listofvalues.append(tt);
                        player7listofvalues.append(ttt);
                        player7listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 8:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player8listofvalues[2] - 15
                    thee = player8listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player8listofvalues[0] + " " + player8listofvalues[1] + ", " + str(player8listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player8listofvalues[:] = []
                        player8listofvalues.append(tt);
                        player8listofvalues.append(ttt);
                        player8listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 9:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player9listofvalues[2] - 15
                    thee = player9listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player9listofvalues[0] + " " + player9listofvalues[1] + ", " + str(player9listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player9listofvalues[:] = []
                        player9listofvalues.append(tt);
                        player9listofvalues.append(ttt);
                        player9listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 10:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player10listofvalues[2] - 15
                    thee = player10listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player10listofvalues[0] + " " + player10listofvalues[1] + ", " + str(player10listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player10listofvalues[:] = []
                        player10listofvalues.append(tt);
                        player10listofvalues.append(ttt);
                        player10listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                        overallrating = round(overallrating / rosternum);
            elif capital == 11:
                    tt = name_gen.listoffirstnamesmale[random.randint(0, 38)]
                    ttt = name_gen.listoflastnames[random.randint(0, 20)]
                    the = player11listofvalues[2] - 15
                    thee = player11listofvalues[2] + 15
                    appearance = random.randint(the, thee);
                    if appearance <= 0:
                        appearance = appearance - 1;
                        appearance = appearance * -1
                    appearance2 = round(appearance / 10)
                    otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if otroteam == team:
                        otroteam = listofteams[random.randint(0, 13)]
                    if luka == "true":
                        tt = "Luka";
                        ttt = "Doncic";
                    if appearance <= 0:
                        appearance = appearance - 1
                        appearance = appearance * -1
                    elif appearance >= 120:
                        while appearance >= 120:
                            appearance = appearance - 1;
                    tradeyn = input("The " + otroteam + " will give you " + tt + " " + ttt + ", " + str(appearance2) + "? Rating in exchange for " + player11listofvalues[0] + " " + player11listofvalues[1] + ", " + str(player11listofvalues[2]) + " Rating (y/n) ")
                    if not tradeyn == "n":
                        print("You traded for a player!")
                        player11listofvalues[:] = []
                        player11listofvalues.append(tt);
                        player11listofvalues.append(ttt);
                        player11listofvalues.append(appearance);
                        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listifvalues[2];
                        overallrating = round(overallrating / rosternum);


def tradeplayer():
    global rosternum;
    if rosternum <= 3:
        print("Sorry, you can't trade because you have the roster minimum.")
    elif rosternum > 3:
        if rosternum == 4:
            tradingfour();
        elif rosternum == 5:
            tradingfive();
        elif rosternum == 7:
            tradingseven();
        elif rosternum == 9:
            tradingnine();
        else:
            tradingeleven();
                        
                        
                        
            
            

def rosterforthree():
    global player1;
    global player2;
    global player3;
    print(player1 + ", " + str(player1listofvalues[2]) + " Rating")
    print(player2 + ", " + str(player2listofvalues[2]) + " Rating")
    print(player3 + ", " + str(player3listofvalues[2]) + " Rating")

def rosterforfour():
    global player1;
    global player2;
    global player3;
    global player4listofvalues;
    print(player1 + ", " + str(player1listofvalues[2]) + " Rating")
    print(player2 + ", " + str(player2listofvalues[2]) + " Rating")
    print(player3 + ", " + str(player3listofvalues[2]) + " Rating")
    print(player4listofvalues[0] + " " + player4listofvalues[1] + ", " + str(player4listofvalues[2]) + " Rating")
def rosterforfive():
    global player1;
    global player2;
    global player3;
    global player4listofvalues;
    global player5listofvalues;
    print(player1 + ", " + str(player1listofvalues[2]) + " Rating")
    print(player2 + ", " + str(player2listofvalues[2]) + " Rating")
    print(player3 + ", " + str(player3listofvalues[2]) + " Rating")
    print(player4listofvalues[0] + " " + player4listofvalues[1] + ", " + str(player4listofvalues[2]) + " Rating")
    print(player5listofvalues[0] + " " + player5listofvalues[1] + ", " + str(player5listofvalues[2]) + " Rating")
    
def rosterforseven():
    global player1;
    global player2;
    global player3;
    global player4listofvalues;
    global player5listofvalues;
    global player6listofvalues;
    global player7listofvalues;
    print(player1 + ", " + str(player1listofvalues[2]) + " Rating")
    print(player2 + ", " + str(player2listofvalues[2]) + " Rating")
    print(player3 + ", " + str(player3listofvalues[2]) + " Rating")
    print(player4listofvalues[0] + " " + player4listofvalues[1] + ", " + str(player4listofvalues[2]) + " Rating")
    print(player5listofvalues[0] + " " + player5listofvalues[1] + ", " + str(player5listofvalues[2]) + " Rating")
    print(player6listofvalues[0] + " " + player6listofvalues[1] + ", " + str(player6listofvalues[2]) + " Rating")
    print(player7listofvalues[0] + " " + player7listofvalues[1] + ", " + str(player7listofvalues[2]) + " Rating")

def rosterfornine():
    global player1;
    global player2;
    global player3;
    global player4listofvalues;
    global player5listofvalues;
    global player6listofvalues;
    global player7listofvalues;
    global player8listofvalues;
    global player9listofvalues;
    print(player1 + ", " + str(player1listofvalues[2]) + " Rating")
    print(player2 + ", " + str(player2listofvalues[2]) + " Rating")
    print(player3 + ", " + str(player3listofvalues[2]) + " Rating")
    print(player4listofvalues[0] + " " + player4listofvalues[1] + ", " + str(player4listofvalues[2]) + " Rating")
    print(player5listofvalues[0] + " " + player5listofvalues[1] + ", " + str(player5listofvalues[2]) + " Rating")
    print(player6listofvalues[0] + " " + player6listofvalues[1] + ", " + str(player6listofvalues[2]) + " Rating")
    print(player7listofvalues[0] + " " + player7listofvalues[1] + ", " + str(player7listofvalues[2]) + " Rating")
    print(player8listofvalues[0] + " " + player8listofvalues[1] + ", " + str(player8listofvalues[2]) + " Rating")
    print(player9listofvalues[0] + " " + player9listofvalues[1] + ", " + str(player9listofvalues[2]) + " Rating")
    
def rosterforeleven():
    global player1;
    global player2;
    global player3;
    global player4listofvalues;
    global player5listofvalues;
    global player6listofvalues;
    global player7listofvalues;
    global player8listofvalues;
    global player9listofvalues;
    global player10listofvalues;
    global player11listofvalues;
    print(player1 + ", " + str(player1listofvalues[2]) + " Rating")
    print(player2 + ", " + str(player2listofvalues[2]) + " Rating")
    print(player3 + ", " + str(player3listofvalues[2]) + " Rating")
    print(player4listofvalues[0] + " " + player4listofvalues[1] + ", " + str(player4listofvalues[2]) + " Rating")
    print(player5listofvalues[0] + " " + player5listofvalues[1] + ", " + str(player5listofvalues[2]) + " Rating")
    print(player6listofvalues[0] + " " + player6listofvalues[1] + ", " + str(player6listofvalues[2]) + " Rating")
    print(player7listofvalues[0] + " " + player7listofvalues[1] + ", " + str(player7listofvalues[2]) + " Rating")
    print(player8listofvalues[0] + " " + player8listofvalues[1] + ", " + str(player8listofvalues[2]) + " Rating")
    print(player9listofvalues[0] + " " + player9listofvalues[1] + ", " + str(player9listofvalues[2]) + " Rating")
    print(player10listofvalues[0] + " " + player10listofvalues[1] + ", " + str(player10listofvalues[2]) + " Rating")
    print(player11listofvalues[0] + " " + player11listofvalues[1] + ", " + str(player11listofvalues[2]) + " Rating")

def puts(word):
    print("\n" + word)
print("What is your first name?")
firstnm_gm = input()
print("What is your last name?")
lastnm_gm = input()

print("Hi, " + firstnm_gm + " " + lastnm_gm + ". Are you ready to start playing? (y/n)")

yntostartgame = input()

if yntostartgame == "n":
    print("No? Then why did you open this game?")
    sys.exit()
elif yntostartgame == "MAT THE W":
    print("Oh yeah!!!! You entered the secret code!")
    print("That means that you get a FREE 120 rating Matthew Mampuzha as one of your players!")
elif yntostartgame == "De Clown Brown" or yntostartgame == "Declan BAD" or yntostartgame == "horror movie" or yntostartgame == "poop":
    print("Oops, it looks like you entered the secret code... of DOOM!")
    doom = "true"
    clown_brown = "true";
elif yntostartgame == "Declan" or yntostartgame == "Redemption":
    print("Oh yeah!!!! You entered a secret code!")
    print("That means that you get a FREE 100 rating Declan Brown as one of your players!")
elif yntostartgame == "Luka Doncic":
    luka = "true";



print("Your team is the " + team + ".")
print("There are 10 games in the season. It is just before the first game.")





def genschedule():
    global opposteam;
    global gamesnumber;
    global schedule;
    gamesnumber = 0;
    game = 0;
    wins = 0;
    losses = 0;
    ties = 0;
    schedule[:] = []
    print("\nHere is your schedule for the year: \n");
    
    while gamesnumber in range(0, 10):
        opposteam = listofteams[random.randint(0, 13)]

        if opposteam == team:
            opposteam = listofteams[random.randint(0, 13)];
        if opposteam == team:
            opposteam = listofteams[random.randint(0, 13)];
        schedule.append(opposteam);
        schedule.append(random.randint(0, 75));
        print(opposteam);
        gamesnumber = gamesnumber + 1;
    print('\n')

genschedule();
        
def genroster():
    global player1listofvalues;
    global player2listofvalues;
    global player3listofvalues;
    global player1;
    global player2;
    global player3;
    global overallrating;
    global rosternum;
    global yntostartgame;
    player1listofvalues = [name_gen.listoffirstnamesmale[random.randint(0, 38)], name_gen.listoflastnames[random.randint(0, 20)], random.randint(1, 50)]
    player2listofvalues = [name_gen.listoffirstnamesmale[random.randint(0, 38)], name_gen.listoflastnames[random.randint(0, 20)], random.randint(1, 50)]
    player3listofvalues = [name_gen.listoffirstnamesmale[random.randint(0, 38)], name_gen.listoflastnames[random.randint(0, 20)], random.randint(1, 50)]
    player1 = player1listofvalues[0] + " " + player1listofvalues[1]
    player2 = player2listofvalues[0] + " " + player2listofvalues[1]
    player3 = player3listofvalues[0] + " " + player3listofvalues[1]
    overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2]
    overallrating = round(overallrating / rosternum);
    if yntostartgame == "MAT THE W":
        player1 = "Matthew Mampuzha (LEGENDARY)"
        player1listofvalues[:] = []
        player1listofvalues.append("Matthew")
        player1listofvalues.append("Mampuzha")
        player1listofvalues.append(120)
        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2]
        overallrating = round(overallrating / rosternum);
    elif doom == "true":
        player2 = "De Clown Brown (BADDDD)"
        player2listofvalues[:] = []
        player2listofvalues.append("De Clown")
        player2listofvalues.append("Brown")
        player2listofvalues.append(-2)
        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2]
        overallrating = round(overallrating / rosternum);
    elif yntostartgame == "Declan" or yntostartgame == "Redemption":
        player3 = "Declan Brown"
        player3listofvalues[:] = []
        player3listofvalues.append("Declan")
        player3listofvalues.append("Brown")
        player3listofvalues.append(100)
        overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2]
        overallrating = round(overallrating / rosternum);
    elif luka == "true":
        player1listofvalues[0] = "Luka";
        player2listofvalues[0] = "Luka";
        player3listofvalues[0] = "Luka";
        player1listofvalues[1] = "Doncic";
        player2listofvalues[1] = "Doncic";
        player3listofvalues[1] = "Doncic";
        player1 = "Luka Doncic";
        player2 = "Luka Doncic";
        player3 = "Luka Doncic";
    

genroster();    

def command():
    global team;
    global firstnm_gm;
    global lastnm_gm;
    global sources;
    global game;
    global player1listofvalues;
    global player2listofvalues;
    global player3listofvalues;
    global player1;
    global player2;
    global player3;
    global rosternum;
    command = input("What would you like to do? Press 1 for roster, 2 for schedule, 3 to view your team's record, 4 to play, 5 to read the lastest news about your team, and 6 to try to trade players and draft picks. \n")
    if command == "1":
        print("\n")
        if rosternum == 3:
            rosterforthree();
        elif rosternum == 4:
            rosterforfour();
        elif rosternum == 5:
            rosterforfive();
        elif rosternum == 7:
            rosterforseven();
        elif rosternum == 9:
            rosterfornine();
        else:
            rosterforeleven();
        puts("Your team's overall rating is: " + str(overallrating) + ".\n")
    elif command == "2":
        print("\nHere is your schedule:\n")
        print(schedule[0])
        print(schedule[2])
        print(schedule[4])
        print(schedule[6])
        print(schedule[8])
        print(schedule[10])
        print(schedule[12])
        print(schedule[14])
        print(schedule[16])
        print(schedule[18] + "\n")
    elif command == "3":
        print("\nYour record is " + str(wins) + "-" + str(losses) + "-" + str(ties) + ".")
        
    elif command == "5":
        mlorfml = random.randint(0, 1)
        if mlorfml == 0:
            first_name_author = name_gen.listoffirstnamesmale[random.randint(0, 38)]
        else:
            first_name_author = name_gen.listoffirstnamesfemale[random.randint(0, 13)]
        selectplayer = random.randint(1, 3)
        if selectplayer == 1:
            firstnmplayer = player1listofvalues[0]
            lastnmplayer = player1listofvalues[1]
        elif selectplayer == 2:
            firstnmplayer = player2listofvalues[0]
            lastnmplayer = player2listofvalues[1]
        else:
            firstnmplayer = player3listofvalues[0]
            lastnmplayer = player3listofvalues[1]    
        journalism.create_article(firstnm_gm, lastnm_gm, firstnmplayer, lastnmplayer, team, sources[random.randint(0, 7)], random.randint(0, 2), first_name_author, name_gen.listoflastnames[random.randint(0, 20)])
        
    elif command == "6":
            tradeplayer();    
        
    else:
        game = game + 10;
        
def command2():
    global sources;
    global game;
    global seed;
    global wins;
    global losses;
    global playoffs;
    global rosternum;
    likeliness = wins - losses;
    if likeliness < 0:
        playoffs = "lower"
    else:
        playoffs = "higher"
    if playoffs == "higher":
        seed = likeliness * -10;
        seed = seed + 50;
        print("\n \n \n \nIt is now the postseason!\n")
        command = input("What would you like to do? Press 1 for roster, 2 for schedule, 3 to view your team's record, 4 to play, and 5 to read the lastest news about your team. You can't trade during the offseason.\n")
        if command == "1":
            print("\n")
            if rosternum == 3:
                rosterforthree();
            elif rosternum == 4:
                rosterforfour();
            elif rosternum == 5:
                rosterforfive();
            elif rosternum == 7:
                rosterforseven();
            elif rosternum == 9:
                rosterfornine();
            else:
                rosterforeleven();
            puts("Your team's overall rating is: " + str(overallrating) + ".\n")
        elif command == "2":
            print("\nHere is your schedule:\n")
            print(schedule[0])
            print(schedule[2])
            print(schedule[4])
            print(schedule[6])
            print(schedule[8])
            print(schedule[10])
            print(schedule[12])
            print(schedule[14])
            print(schedule[16])
            print(schedule[18] + "\n")
        elif command == "3":
            print("\nYour record is " + str(wins) + "-" + str(losses) + "-" + str(ties) + ".")
        
        elif command == "5":
            last_name_author = name_gen.listoflastnames[random.randint(0, 20)]
            mlorfml = random.randint(0, 1)
            if mlorfml == 0:
                first_name_author = name_gen.listoffirstnamesmale[random.randint(0, 38)]
            else:
                first_name_author = name_gen.listoffirstnamesfemale[random.randint(0, 13)]
            selectplayer = random.randint(1, 3)
            if selectplayer == 1:
                firstnmplayer = player1listofvalues[0]
                lastnmplayer = player1listofvalues[1]
            elif selectplayer == 2:
                firstnmplayer = player2listofvalues[0]
                lastnmplayer = player2listofvalues[1]
            else:
                firstnmplayer = player3listofvalues[0]
                lastnmplayer = player3listofvalues[1]
                
            if luka == "true":
                first_name_author = "Luka";
                last_name_author = "Doncic";
            journalism.create_article(firstnm_gm, lastnm_gm, firstnmplayer, lastnmplayer, team, sources[random.randint(0, 7)], random.randint(0, 2), first_name_author, last_name_author)
        
        
        
        else:
            game = game + 10;
    else:
        print("That is the end of the season. Next up: the draft.")


def playplayoffs():
    global game;
    global overallrating;
    global schedule;
    global odds;
    global outcome;
    global wins;
    global losses;
    global ties;
    global seed;
    global playofffinish;
    playoffteam = listofteams[random.randint(0, 13)]
    playoffrating = seed + random.randint(-15, 15);
    if playoffrating <= 0:
        playoffrating = playoffrating - 1
        playoffrating = playoffrating * -1;
    print("\nYou are playing the " + playoffteam + ". They have a " + str(playoffrating) + " overall rating compared to your " + str(overallrating) + " overall rating. Press enter to simulate the game.")
    g = input()
    odds = playoffrating + overallrating;
    outcome = random.randint(0, odds)
    if playoffrating > outcome:
        playofffinish = "loss"
    else:
        playofffinish = "win"
    
    homescore = random.randint(0, 30)
    visitorscore = random.randint(0, 30)
    if homescore == visitorscore:
        homescore = homescore + 1;
    print("It was a " + playofffinish + ". The final score was " + str(homescore) + "-" + str(visitorscore) + ".");
    if playofffinish == "win":
        wins = wins + 1;
    elif playofffinish == "loss":
        losses = losses + 1;
        print("That's it for the season!")
    else:
        ties = ties + 1;
def playchampionship():
    global game;
    global overallrating;
    global schedule;
    global odds;
    global outcome;
    global wins;
    global losses;
    global ties;
    global seed;
    global playofffinish;
    playoffteam = listofteams[random.randint(0, 13)]
    playoffrating = random.randint(52, 90);
    print("\n\n\n\n\nTHIS IS THE CHAMPIONSHIP!!!!\n\n\n\nYou are playing the " + playoffteam + ". They have a " + str(playoffrating) + " overall rating compared to your " + str(overallrating) + " overall rating. Press enter to simulate the game.")
    g = input()
    odds = playoffrating + overallrating;
    outcome = random.randint(0, odds)
    if playoffrating > outcome:
        playofffinish = "loss"
    else:
        playofffinish = "win"
    
    homescore = random.randint(0, 30)
    visitorscore = random.randint(0, 30)
    if homescore == visitorscore:
        homescore = homescore + 1;
    print("It was a " + playofffinish + ". The final score was " + str(homescore) + "-" + str(visitorscore) + ".");
    if playofffinish == "win":
        wins = wins + 1;
    elif playofffinish == "loss":
        losses = losses + 1;
        print("That's it for the season!")
    else:
        ties = ties + 1;
    
    
    

def playgame():
    global game;
    global overallrating;
    global schedule;
    global odds;
    global outcome;
    global wins;
    global losses;
    global ties;
    gameselection = game - 10
    gameselection = gameselection / 10
    gameselection = gameselection * 2
    gameteam = schedule[int(gameselection)]
    gamerating = schedule[int(gameselection) + 1]
    print("\nYou are playing the " + gameteam + ". They have a " + str(gamerating) + " overall rating compared to your " + str(overallrating) + " overall rating. Press enter to simulate the game.")
    g = input()
    odds = gamerating + overallrating;
    outcome = random.randint(0, odds)
    if gamerating > outcome:
        gamefinish = "loss"
    else:
        gamefinish = "win"
    
    homescore = random.randint(0, 30)
    visitorscore = random.randint(0, 30)
    if homescore == visitorscore:
        gamefinish = "tie"
    print("It was a " + gamefinish + ". The final score was " + str(homescore) + "-" + str(visitorscore) + ".");
    if gamefinish == "win":
        wins = wins + 1;
    elif gamefinish == "loss":
        losses = losses + 1;
    else:
        ties = ties + 1;

def gameplay():
    global game;
    while game in (0, 5):
        command();
    playgame();
    command();

    while game in range(0, 15):
        command();

    playgame();
    command();
    while game in range(0, 25):
        command();

    playgame();
    command();

    while game in range(0, 35):
        command();

    playgame();
    command();

    while game in range(0, 45):
        command();
    playgame();
    command();

    while game in range(0, 55):
        command();
    playgame();
    command();

    while game in range(0, 65):
        command();
    playgame();
    command();

    while game in range(0, 75):
        command();
    playgame();
    command();

    while game in range(0, 85):
        command();
    playgame();
    command();

    while game in range(0, 95):
        command();
    playgame();
    command2();
    if playoffs == "higher":
        while game in range(0, 105):
            command2();
        playplayoffs();
        if playofffinish == "win":
            while game in range(0, 115):
                command2();
            playplayoffs();
            if playofffinish == "win":
                while game in range(0, 125):
                    command2();
                playplayoffs();
                if playofffinish == "win":
                    while game in range(0, 135):
                        command2();
                    playchampionship();
                    if playofffinish == "win":
                        print("I guess you won the championship that season! But it's on to next season and the draft.")
gameplay();

def draftfirst4():
    global player4listofvalues;
    global draft1first;
    global draft1last;
    global draft1rating;
    draft1rating = ((draft1rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft1rating <= 0:
        draft1rating = (draft1rating - 1) * -1;
    player4listofvalues.append(draft1first);
    player4listofvalues.append(draft1last);
    player4listofvalues.append(draft1rating);
def draftsecond4():
    global player4listofvalues;
    global draft2first;
    global draft2last;
    global draft2rating;
    draft2rating = ((draft2rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft2rating <= 0:
        draft2rating = (draft2rating - 1) * -1;
    player4listofvalues.append(draft2first);
    player4listofvalues.append(draft2last);
    player4listofvalues.append(draft2rating);

def draftthird4():
    global player4listofvalues;
    global draft3first;
    global draft3last;
    global draft3rating;
    draft3rating = ((draft3rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft3rating <= 0:
        draft3rating = (draft3rating - 1) * -1;
    player4listofvalues.append(draft3first);
    player4listofvalues.append(draft3last);
    player4listofvalues.append(draft3rating);
    
def draftfourth4():
    global player4listofvalues;
    global draft4first;
    global draft4last;
    global draft4rating;
    draft4rating = ((draft4rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft4rating <= 0:
        draft4rating = (draft4rating - 1) * -1;
    player4listofvalues.append(draft4first);
    player4listofvalues.append(draft4last);
    player4listofvalues.append(draft4rating);
    
def draftfirstsecond5():
    global player5listofvalues;
    global draft1first;
    global draft1last;
    global draft1rating;
    draft1rating = ((draft1rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft1rating <= 0:
        draft1rating = (draft1rating - 1) * -1;
    player5listofvalues.append(draft1first);
    player5listofvalues.append(draft1last);
    player5listofvalues.append(draft1rating);
def draftsecondsecond5():
    global player5listofvalues;
    global draft2first;
    global draft2last;
    global draft2rating;
    draft2rating = ((draft2rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft2rating <= 0:
        draft2rating = (draft2rating - 1) * -1;
    player5listofvalues.append(draft2first);
    player5listofvalues.append(draft2last);
    player5listofvalues.append(draft2rating);

def draftthirdsecond5():
    global player5listofvalues;
    global draft3first;
    global draft3last;
    global draft3rating;
    draft3rating = ((draft3rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft3rating <= 0:
        draft3rating = (draft3rating - 1) * -1;
    player5listofvalues.append(draft3first);
    player5listofvalues.append(draft3last);
    player5listofvalues.append(draft3rating);
    
def draftfourthsecond5():
    global player5listofvalues;
    global draft4first;
    global draft4last;
    global draft4rating;
    draft4rating = ((draft4rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft4rating <= 0:
        draft4rating = (draft4rating - 1) * -1;
    player5listofvalues.append(draft4first);
    player5listofvalues.append(draft4last);
    player5listofvalues.append(draft4rating);
    
def draftfirst6():
    global player6listofvalues;
    global draft1first;
    global draft1last;
    global draft1rating;
    draft1rating = ((draft1rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft1rating <= 0:
        draft1rating = (draft1rating - 1) * -1;
    player6listofvalues.append(draft1first);
    player6listofvalues.append(draft1last);
    player6listofvalues.append(draft1rating);
def draftsecond6():
    global player6listofvalues;
    global draft2first;
    global draft2last;
    global draft2rating;
    draft2rating = ((draft2rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft2rating <= 0:
        draft2rating = (draft2rating - 1) * -1;
    player6listofvalues.append(draft2first);
    player6listofvalues.append(draft2last);
    player6listofvalues.append(draft2rating);

def draftthird6():
    global player6listofvalues;
    global draft3first;
    global draft3last;
    global draft3rating;
    draft3rating = ((draft3rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft3rating <= 0:
        draft3rating = (draft3rating - 1) * -1;
    player6listofvalues.append(draft3first);
    player6listofvalues.append(draft3last);
    player6listofvalues.append(draft3rating);
    
def draftfourth6():
    global player6listofvalues;
    global draft4first;
    global draft4last;
    global draft4rating;
    draft4rating = ((draft4rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft4rating <= 0:
        draft4rating = (draft4rating - 1) * -1;
    player6listofvalues.append(draft4first);
    player6listofvalues.append(draft4last);
    player6listofvalues.append(draft4rating);
    
def draftfirstsecond7():
    global player7listofvalues;
    global draft1first;
    global draft1last;
    global draft1rating;
    draft1rating = ((draft1rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft1rating <= 0:
        draft1rating = (draft1rating - 1) * -1;
    player7listofvalues.append(draft1first);
    player7listofvalues.append(draft1last);
    player7listofvalues.append(draft1rating);
def draftsecondsecond7():
    global player7listofvalues;
    global draft2first;
    global draft2last;
    global draft2rating;
    draft2rating = ((draft2rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft2rating <= 0:
        draft2rating = (draft2rating - 1) * -1;
    player7listofvalues.append(draft2first);
    player7listofvalues.append(draft2last);
    player7listofvalues.append(draft2rating);

def draftthirdsecond7():
    global player7listofvalues;
    global draft3first;
    global draft3last;
    global draft3rating;
    draft3rating = ((draft3rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft3rating <= 0:
        draft3rating = (draft3rating - 1) * -1;
    player7listofvalues.append(draft3first);
    player7listofvalues.append(draft3last);
    player7listofvalues.append(draft3rating);
    
def draftfourthsecond7():
    global player7listofvalues;
    global draft4first;
    global draft4last;
    global draft4rating;
    draft4rating = ((draft4rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft4rating <= 0:
        draft4rating = (draft4rating - 1) * -1;
    player7listofvalues.append(draft4first);
    player7listofvalues.append(draft4last);
    player7listofvalues.append(draft4rating);
    
def draftfirst8():
    global player8listofvalues;
    global draft1first;
    global draft1last;
    global draft1rating;
    draft1rating = ((draft1rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft1rating <= 0:
        draft1rating = (draft1rating - 1) * -1;
    player8listofvalues.append(draft1first);
    player8listofvalues.append(draft1last);
    player8listofvalues.append(draft1rating);
def draftsecond8():
    global player8listofvalues;
    global draft2first;
    global draft2last;
    global draft2rating;
    draft2rating = ((draft2rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft2rating <= 0:
        draft2rating = (draft2rating - 1) * -1;
    player8listofvalues.append(draft2first);
    player8listofvalues.append(draft2last);
    player8listofvalues.append(draft2rating);

def draftthird8():
    global player8listofvalues;
    global draft3first;
    global draft3last;
    global draft3rating;
    draft3rating = ((draft3rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft3rating <= 0:
        draft3rating = (draft3rating - 1) * -1;
    player8listofvalues.append(draft3first);
    player8listofvalues.append(draft3last);
    player8listofvalues.append(draft3rating);
    
def draftfourth8():
    global player8listofvalues;
    global draft4first;
    global draft4last;
    global draft4rating;
    draft4rating = ((draft4rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft4rating <= 0:
        draft4rating = (draft4rating - 1) * -1;
    player8listofvalues.append(draft4first);
    player8listofvalues.append(draft4last);
    player8listofvalues.append(draft4rating);
    
def draftfirstsecond9():
    global player9listofvalues;
    global draft1first;
    global draft1last;
    global draft1rating;
    draft1rating = ((draft1rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft1rating <= 0:
        draft1rating = (draft1rating - 1) * -1;
    player9listofvalues.append(draft1first);
    player9listofvalues.append(draft1last);
    player9listofvalues.append(draft1rating);
def draftsecondsecond9():
    global player9listofvalues;
    global draft2first;
    global draft2last;
    global draft2rating;
    draft2rating = ((draft2rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft2rating <= 0:
        draft2rating = (draft2rating - 1) * -1;
    player9listofvalues.append(draft2first);
    player9listofvalues.append(draft2last);
    player9listofvalues.append(draft2rating);

def draftthirdsecond9():
    global player9listofvalues;
    global draft3first;
    global draft3last;
    global draft3rating;
    draft3rating = ((draft3rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft3rating <= 0:
        draft3rating = (draft3rating - 1) * -1;
    player9listofvalues.append(draft3first);
    player9listofvalues.append(draft3last);
    player9listofvalues.append(draft3rating);
    
def draftfourthsecond9():
    global player9listofvalues;
    global draft4first;
    global draft4last;
    global draft4rating;
    draft4rating = ((draft4rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft4rating <= 0:
        draft4rating = (draft4rating - 1) * -1;
    player9listofvalues.append(draft4first);
    player9listofvalues.append(draft4last);
    player9listofvalues.append(draft4rating);
    
def draftfirst10():
    global player10listofvalues;
    global draft1first;
    global draft1last;
    global draft1rating;
    draft1rating = ((draft1rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft1rating <= 0:
        draft1rating = (draft1rating - 1) * -1;
    player10listofvalues.append(draft1first);
    player10listofvalues.append(draft1last);
    player10listofvalues.append(draft1rating);
def draftsecond10():
    global player10listofvalues;
    global draft2first;
    global draft2last;
    global draft2rating;
    draft2rating = ((draft2rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft2rating <= 0:
        draft2rating = (draft2rating - 1) * -1;
    player10listofvalues.append(draft2first);
    player10listofvalues.append(draft2last);
    player10listofvalues.append(draft2rating);

def draftthird10():
    global player10listofvalues;
    global draft3first;
    global draft3last;
    global draft3rating;
    draft3rating = ((draft3rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft3rating <= 0:
        draft3rating = (draft3rating - 1) * -1;
    player10listofvalues.append(draft3first);
    player10listofvalues.append(draft3last);
    player10listofvalues.append(draft3rating);
    
def draftfourth10():
    global player10listofvalues;
    global draft4first;
    global draft4last;
    global draft4rating;
    draft4rating = ((draft4rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft4rating <= 0:
        draft4rating = (draft4rating - 1) * -1;
    player10listofvalues.append(draft4first);
    player10listofvalues.append(draft4last);
    player10listofvalues.append(draft4rating);
    
def draftfirstsecond11():
    global player11listofvalues;
    global draft1first;
    global draft1last;
    global draft1rating;
    draft1rating = ((draft1rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft1rating <= 0:
        draft1rating = (draft1rating - 1) * -1;
    player11listofvalues.append(draft1first);
    player11listofvalues.append(draft1last);
    player11listofvalues.append(draft1rating);
def draftsecondsecond11():
    global player11listofvalues;
    global draft2first;
    global draft2last;
    global draft2rating;
    draft2rating = ((draft2rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft2rating <= 0:
        draft2rating = (draft2rating - 1) * -1;
    player11listofvalues.append(draft2first);
    player11listofvalues.append(draft2last);
    player11listofvalues.append(draft2rating);

def draftthirdsecond11():
    global player11listofvalues;
    global draft3first;
    global draft3last;
    global draft3rating;
    draft3rating = ((draft3rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft3rating <= 0:
        draft3rating = (draft3rating - 1) * -1;
    player11listofvalues.append(draft3first);
    player11listofvalues.append(draft3last);
    player11listofvalues.append(draft3rating);
    
def draftfourthsecond11():
    global player11listofvalues;
    global draft4first;
    global draft4last;
    global draft4rating;
    draft4rating = ((draft4rating * 10) + random.randint(0, 9)) + random.randint(-30, 30);
    if draft4rating <= 0:
        draft4rating = (draft4rating - 1) * -1;
    player11listofvalues.append(draft4first);
    player11listofvalues.append(draft4last);
    player11listofvalues.append(draft4rating);

def draft1():
    global rosternum;
    global drafted1;
    global drafted2;
    global draft1first;
    global draft1last;
    global draft1rating;
    global draft2first;
    global draft2last;
    global draft2rating;
    global draft3first;
    global draft3last;
    global draft3rating;
    global draft4first;
    global draft4last;
    global draft4rating;
    print("----DRAFT----")
    print("Welcome to the draft! This is the best part of being a manager! You get to choose who to draft! You will get " + str(draftpicksnum) + " draft picks. Are you ready? Note: The rating of the players drafted might change up to 30 points in either direction after the draft. If you see a rating of, for example, 5?, that means that the current rating of the player is \"50-something\". \n\nPress ENTER to continue")
    t = input()
    
    
    draft1first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft1last = name_gen.listoflastnames[random.randint(0, 20)]
    draft1rating = random.randint(0, 8)
    draft2first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft2last = name_gen.listoflastnames[random.randint(0, 20)]
    draft2rating = random.randint(0, 8)
    draft3first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft3last = name_gen.listoflastnames[random.randint(0, 20)]
    draft3rating = random.randint(0, 8)
    draft4first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft4last = name_gen.listoflastnames[random.randint(0, 20)]
    draft4rating = random.randint(0, 8)
    
    if luka == "true":
        draft1first = "Luka";
        draft2first = "Luka";
        draft3first = "Luka";
        draft4first = "Luka";
        draft1last = "Doncic";
        draft2last = "Doncic";
        draft3last = "Doncic";
        draft4last = "Doncic";

    print("\n \n \n \nSelection 1: " + draft1first + " " + draft1last + "\n Rating: " + str(draft1rating) + "? \n Press 1 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 2: " + draft2first + " " + draft2last + "\n Rating: " + str(draft2rating) + "?  \n Press 2 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 3: " + draft3first + " " + draft3last + "\n Rating: " + str(draft3rating) + "?  \n Press 3 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 4: " + draft4first + " " + draft4last + "\n Rating: " + str(draft4rating) + "?  \n Press 4 to draft this player \n \n \n \n")


    firstpick = input("What is the number of the first player you would like to draft? ");

    if firstpick == "1":
        draftfirst4();
        print("Okay, you drafted " + draft1first + " " + draft1last + ".")
    elif firstpick == "2":
        draftsecond4();
        print("Okay, you drafted " + draft2first + " " + draft2last + ".")
    elif firstpick == "3":
        draftthird4();
        print("Okay, you drafted " + draft3first + " " + draft3last + ".")
    else:
        draftfourth4();
        print("Okay, you drafted " + draft4first + " " + draft4last + ".")

        
        
        
    draft1first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft1last = name_gen.listoflastnames[random.randint(0, 20)]
    draft1rating = random.randint(0, 8)
    draft2first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft2last = name_gen.listoflastnames[random.randint(0, 20)]
    draft2rating = random.randint(0, 8)
    draft3first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft3last = name_gen.listoflastnames[random.randint(0, 20)]
    draft3rating = random.randint(0, 8)
    draft4first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft4last = name_gen.listoflastnames[random.randint(0, 20)]
    draft4rating = random.randint(0, 8)
    
    if luka == "true":
        draft1first = "Luka";
        draft2first = "Luka";
        draft3first = "Luka";
        draft4first = "Luka";
        draft1last = "Doncic";
        draft2last = "Doncic";
        draft3last = "Doncic";
        draft4last = "Doncic";
    print("\n \n \n \nSelection 1: " + draft1first + " " + draft1last + "\n Rating: " + str(draft1rating) + "? \n Press 1 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 2: " + draft2first + " " + draft2last + "\n Rating: " + str(draft2rating) + "?  \n Press 2 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 3: " + draft3first + " " + draft3last + "\n Rating: " + str(draft3rating) + "?  \n Press 3 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 4: " + draft4first + " " + draft4last + "\n Rating: " + str(draft4rating) + "?  \n Press 4 to draft this player \n \n \n \n")


    secondpick = input("What is the number of the second player you would like to draft? ");

    if secondpick == "1":
        draftfirstsecond5();
        print("Okay, you drafted " + draft1first + " " + draft1last + ".")
    elif secondpick == "2":
        draftsecondsecond5();
        print("Okay, you drafted " + draft2first + " " + draft2last + ".")
    elif secondpick == "3":
        draftthirdsecond5();
        print("Okay, you drafted " + draft3first + " " + draft3last + ".")
    else:
        draftfourthsecond5();
        print("Okay, you drafted " + draft4first + " " + draft4last + ".")
        
def draft2():
    global rosternum;
    global drafted1;
    global drafted2;
    global draft1first;
    global draft1last;
    global draft1rating;
    global draft2first;
    global draft2last;
    global draft2rating;
    global draft3first;
    global draft3last;
    global draft3rating;
    global draft4first;
    global draft4last;
    global draft4rating;
    print("----DRAFT----")
    print("Welcome to the draft! This is the best part of being a manager! You get to choose who to draft! You will get " + str(draftpicksnum) + " draft picks. Are you ready? Note: The rating of the players drafted might change up to 30 points in either direction after the draft. If you see a rating of, for example, 5?, that means that the current rating of the player is \"50-something\". \n\nPress ENTER to continue")
    t = input()
    
    
    draft1first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft1last = name_gen.listoflastnames[random.randint(0, 20)]
    draft1rating = random.randint(0, 8)
    draft2first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft2last = name_gen.listoflastnames[random.randint(0, 20)]
    draft2rating = random.randint(0, 8)
    draft3first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft3last = name_gen.listoflastnames[random.randint(0, 20)]
    draft3rating = random.randint(0, 8)
    draft4first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft4last = name_gen.listoflastnames[random.randint(0, 20)]
    draft4rating = random.randint(0, 8)
    
    if luka == "true":
        draft1first = "Luka";
        draft2first = "Luka";
        draft3first = "Luka";
        draft4first = "Luka";
        draft1last = "Doncic";
        draft2last = "Doncic";
        draft3last = "Doncic";
        draft4last = "Doncic";

    print("\n \n \n \nSelection 1: " + draft1first + " " + draft1last + "\n Rating: " + str(draft1rating) + "? \n Press 1 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 2: " + draft2first + " " + draft2last + "\n Rating: " + str(draft2rating) + "?  \n Press 2 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 3: " + draft3first + " " + draft3last + "\n Rating: " + str(draft3rating) + "?  \n Press 3 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 4: " + draft4first + " " + draft4last + "\n Rating: " + str(draft4rating) + "?  \n Press 4 to draft this player \n \n \n \n")


    firstpick = input("What is the number of the first player you would like to draft? ");

    if firstpick == "1":
        draftfirst6();
        print("Okay, you drafted " + draft1first + " " + draft1last + ".")
    elif firstpick == "2":
        draftsecond6();
        print("Okay, you drafted " + draft2first + " " + draft2last + ".")
    elif firstpick == "3":
        draftthird6();
        print("Okay, you drafted " + draft3first + " " + draft3last + ".")
    else:
        draftfourth6();
        print("Okay, you drafted " + draft4first + " " + draft4last + ".")

        
        
        
    draft1first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft1last = name_gen.listoflastnames[random.randint(0, 20)]
    draft1rating = random.randint(0, 8)
    draft2first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft2last = name_gen.listoflastnames[random.randint(0, 20)]
    draft2rating = random.randint(0, 8)
    draft3first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft3last = name_gen.listoflastnames[random.randint(0, 20)]
    draft3rating = random.randint(0, 8)
    draft4first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft4last = name_gen.listoflastnames[random.randint(0, 20)]
    draft4rating = random.randint(0, 8)
    
    if luka == "true":
        draft1first = "Luka";
        draft2first = "Luka";
        draft3first = "Luka";
        draft4first = "Luka";
        draft1last = "Doncic";
        draft2last = "Doncic";
        draft3last = "Doncic";
        draft4last = "Doncic";
    
    print("\n \n \n \nSelection 1: " + draft1first + " " + draft1last + "\n Rating: " + str(draft1rating) + "? \n Press 1 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 2: " + draft2first + " " + draft2last + "\n Rating: " + str(draft2rating) + "?  \n Press 2 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 3: " + draft3first + " " + draft3last + "\n Rating: " + str(draft3rating) + "?  \n Press 3 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 4: " + draft4first + " " + draft4last + "\n Rating: " + str(draft4rating) + "?  \n Press 4 to draft this player \n \n \n \n")


    secondpick = input("What is the number of the second player you would like to draft? ");

    if secondpick == "1":
        draftfirstsecond7();
        print("Okay, you drafted " + draft1first + " " + draft1last + ".")
    elif secondpick == "2":
        draftsecondsecond7();
        print("Okay, you drafted " + draft2first + " " + draft2last + ".")
    elif secondpick == "3":
        draftthirdsecond7();
        print("Okay, you drafted " + draft3first + " " + draft3last + ".")
    else:
        draftfourthsecond7();
        print("Okay, you drafted " + draft4first + " " + draft4last + ".")
        

    
draft1();    

rosternum = rosternum + 2;
overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2];
overallrating = round(overallrating / rosternum);
game = 0;
wins = 0;
losses = 0;
ties = 0;

genschedule();

gameplay();

draft2();

rosternum = rosternum + 2;
overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2];
overallrating = round(overallrating / rosternum);
game = 0;
wins = 0;
losses = 0;
ties = 0;

genschedule();

gameplay();

def draft3():
    global rosternum;
    global drafted1;
    global drafted2;
    global draft1first;
    global draft1last;
    global draft1rating;
    global draft2first;
    global draft2last;
    global draft2rating;
    global draft3first;
    global draft3last;
    global draft3rating;
    global draft4first;
    global draft4last;
    global draft4rating;
    print("----DRAFT----")
    print("Welcome to the draft! This is the best part of being a manager! You get to choose who to draft! You will get " + str(draftpicksnum) + " draft picks. Are you ready? Note: The rating of the players drafted might change up to 30 points in either direction after the draft. If you see a rating of, for example, 5?, that means that the current rating of the player is \"50-something\". \n\nPress ENTER to continue")
    t = input()
    
    
    draft1first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft1last = name_gen.listoflastnames[random.randint(0, 20)]
    draft1rating = random.randint(0, 8)
    draft2first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft2last = name_gen.listoflastnames[random.randint(0, 20)]
    draft2rating = random.randint(0, 8)
    draft3first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft3last = name_gen.listoflastnames[random.randint(0, 20)]
    draft3rating = random.randint(0, 8)
    draft4first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft4last = name_gen.listoflastnames[random.randint(0, 20)]
    draft4rating = random.randint(0, 8)
    
    if luka == "true":
        draft1first = "Luka";
        draft2first = "Luka";
        draft3first = "Luka";
        draft4first = "Luka";
        draft1last = "Doncic";
        draft2last = "Doncic";
        draft3last = "Doncic";
        draft4last = "Doncic";

    print("\n \n \n \nSelection 1: " + draft1first + " " + draft1last + "\n Rating: " + str(draft1rating) + "? \n Press 1 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 2: " + draft2first + " " + draft2last + "\n Rating: " + str(draft2rating) + "?  \n Press 2 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 3: " + draft3first + " " + draft3last + "\n Rating: " + str(draft3rating) + "?  \n Press 3 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 4: " + draft4first + " " + draft4last + "\n Rating: " + str(draft4rating) + "?  \n Press 4 to draft this player \n \n \n \n")


    firstpick = input("What is the number of the first player you would like to draft? ");

    if firstpick == "1":
        draftfirst8();
        print("Okay, you drafted " + draft1first + " " + draft1last + ".")
    elif firstpick == "2":
        draftsecond8();
        print("Okay, you drafted " + draft2first + " " + draft2last + ".")
    elif firstpick == "3":
        draftthird8();
        print("Okay, you drafted " + draft3first + " " + draft3last + ".")
    else:
        draftfourth8();
        print("Okay, you drafted " + draft4first + " " + draft4last + ".")

        
        
        
    draft1first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft1last = name_gen.listoflastnames[random.randint(0, 20)]
    draft1rating = random.randint(0, 8)
    draft2first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft2last = name_gen.listoflastnames[random.randint(0, 20)]
    draft2rating = random.randint(0, 8)
    draft3first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft3last = name_gen.listoflastnames[random.randint(0, 20)]
    draft3rating = random.randint(0, 8)
    draft4first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft4last = name_gen.listoflastnames[random.randint(0, 20)]
    draft4rating = random.randint(0, 8)
    
    if luka == "true":
        draft1first = "Luka";
        draft2first = "Luka";
        draft3first = "Luka";
        draft4first = "Luka";
        draft1last = "Doncic";
        draft2last = "Doncic";
        draft3last = "Doncic";
        draft4last = "Doncic";
    
    print("\n \n \n \nSelection 1: " + draft1first + " " + draft1last + "\n Rating: " + str(draft1rating) + "? \n Press 1 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 2: " + draft2first + " " + draft2last + "\n Rating: " + str(draft2rating) + "?  \n Press 2 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 3: " + draft3first + " " + draft3last + "\n Rating: " + str(draft3rating) + "?  \n Press 3 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 4: " + draft4first + " " + draft4last + "\n Rating: " + str(draft4rating) + "?  \n Press 4 to draft this player \n \n \n \n")


    secondpick = input("What is the number of the second player you would like to draft? ");

    if secondpick == "1":
        draftfirstsecond9();
        print("Okay, you drafted " + draft1first + " " + draft1last + ".")
    elif secondpick == "2":
        draftsecondsecond9();
        print("Okay, you drafted " + draft2first + " " + draft2last + ".")
    elif secondpick == "3":
        draftthirdsecond9();
        print("Okay, you drafted " + draft3first + " " + draft3last + ".")
    else:
        draftfourthsecond9();
        print("Okay, you drafted " + draft4first + " " + draft4last + ".")
        
def draft4():
    global rosternum;
    global drafted1;
    global drafted2;
    global draft1first;
    global draft1last;
    global draft1rating;
    global draft2first;
    global draft2last;
    global draft2rating;
    global draft3first;
    global draft3last;
    global draft3rating;
    global draft4first;
    global draft4last;
    global draft4rating;
    print("----DRAFT----")
    print("Welcome to the draft! This is the best part of being a manager! You get to choose who to draft! You will get " + str(draftpicksnum) + " draft picks. Are you ready? Note: The rating of the players drafted might change up to 30 points in either direction after the draft. If you see a rating of, for example, 5?, that means that the current rating of the player is \"50-something\". \n\nPress ENTER to continue")
    t = input()
    
    
    draft1first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft1last = name_gen.listoflastnames[random.randint(0, 20)]
    draft1rating = random.randint(0, 8)
    draft2first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft2last = name_gen.listoflastnames[random.randint(0, 20)]
    draft2rating = random.randint(0, 8)
    draft3first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft3last = name_gen.listoflastnames[random.randint(0, 20)]
    draft3rating = random.randint(0, 8)
    draft4first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft4last = name_gen.listoflastnames[random.randint(0, 20)]
    draft4rating = random.randint(0, 8)
    
    if luka == "true":
        draft1first = "Luka";
        draft2first = "Luka";
        draft3first = "Luka";
        draft4first = "Luka";
        draft1last = "Doncic";
        draft2last = "Doncic";
        draft3last = "Doncic";
        draft4last = "Doncic";

    print("\n \n \n \nSelection 1: " + draft1first + " " + draft1last + "\n Rating: " + str(draft1rating) + "? \n Press 1 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 2: " + draft2first + " " + draft2last + "\n Rating: " + str(draft2rating) + "?  \n Press 2 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 3: " + draft3first + " " + draft3last + "\n Rating: " + str(draft3rating) + "?  \n Press 3 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 4: " + draft4first + " " + draft4last + "\n Rating: " + str(draft4rating) + "?  \n Press 4 to draft this player \n \n \n \n")


    firstpick = input("What is the number of the first player you would like to draft? ");

    if firstpick == "1":
        draftfirst10();
        print("Okay, you drafted " + draft1first + " " + draft1last + ".")
    elif firstpick == "2":
        draftsecond10();
        print("Okay, you drafted " + draft2first + " " + draft2last + ".")
    elif firstpick == "3":
        draftthird10();
        print("Okay, you drafted " + draft3first + " " + draft3last + ".")
    else:
        draftfourth10();
        print("Okay, you drafted " + draft4first + " " + draft4last + ".")

    draft1first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft1last = name_gen.listoflastnames[random.randint(0, 20)]
    draft1rating = random.randint(0, 8)
    draft2first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft2last = name_gen.listoflastnames[random.randint(0, 20)]
    draft2rating = random.randint(0, 8)
    draft3first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft3last = name_gen.listoflastnames[random.randint(0, 20)]
    draft3rating = random.randint(0, 8)
    draft4first = name_gen.listoffirstnamesmale[random.randint(0, 38)]
    draft4last = name_gen.listoflastnames[random.randint(0, 20)]
    draft4rating = random.randint(0, 8)
    if luka == "true":
        draft1first = "Luka";
        draft2first = "Luka";
        draft3first = "Luka";
        draft4first = "Luka";
        draft1last = "Doncic";
        draft2last = "Doncic";
        draft3last = "Doncic";
        draft4last = "Doncic";


    print("\n \n \n \nSelection 1: " + draft1first + " " + draft1last + "\n Rating: " + str(draft1rating) + "? \n Press 1 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 2: " + draft2first + " " + draft2last + "\n Rating: " + str(draft2rating) + "?  \n Press 2 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 3: " + draft3first + " " + draft3last + "\n Rating: " + str(draft3rating) + "?  \n Press 3 to draft this player \n \n \n \n")
    print("\n \n \n \nSelection 4: " + draft4first + " " + draft4last + "\n Rating: " + str(draft4rating) + "?  \n Press 4 to draft this player \n \n \n \n")


    secondpick = input("What is the number of the second player you would like to draft? ");

    if secondpick == "1":
        draftfirstsecond11();
        print("Okay, you drafted " + draft1first + " " + draft1last + ".")
    elif secondpick == "2":
        draftsecondsecond11();
        print("Okay, you drafted " + draft2first + " " + draft2last + ".")
    elif secondpick == "3":
        draftthirdsecond11();
        print("Okay, you drafted " + draft3first + " " + draft3last + ".")
    else:
        draftfourthsecond11();
        print("Okay, you drafted " + draft4first + " " + draft4last + ".")

        
draft3();

rosternum = rosternum + 2;
overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2];
overallrating = round(overallrating / rosternum);
game = 0;
wins = 0;
losses = 0;
ties = 0;

genschedule();

gameplay();

draft4();


print(player10listofvalues)
print(player11listofvalues)
rosternum = rosternum + 2;
overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listofvalues[2];
overallrating = round(overallrating / rosternum);
game = 0;
wins = 0;
losses = 0;
ties = 0;

genschedule();

gameplay();

def draftoption():
    print("Since you have reached the roster maximum, would you like to use your draft picks to upgrade your current players? Press 1 for upgrading your first player, 2 for upgrading your second, 3 for your third, 4 for fourth, 5 for fifth, 6 for sixth, 7 for seventh, 8 for eighth, 9 for ninth, 10 for tenth, and 11 for the eleventh. ")
    upgrade = input()
    if upgrade == "1":
        ratingg = player1listofvalues[2]
        ratingg = ratingg + 10;
        if ratingg >= 120:
            while ratingg >= 120:
                ratingg = ratingg - 1;
        player1listofvalues[2] = ratingg;
    elif upgrade == "2":
        ratingg = player2listofvalues[2]
        ratingg = ratingg + 10;
        player2listofvalues[2] = ratingg;
    elif upgrade == "3":
        ratingg = player3listofvalues[2]
        ratingg = ratingg + 10;
        player3listofvalues[2] = ratingg;
    elif upgrade == "4":
        ratingg = player4listofvalues[2]
        ratingg = ratingg + 10;
        player4listofvalues[2] = ratingg;
    elif upgrade == "5":
        ratingg = player5listofvalues[2]
        ratingg = ratingg + 10;
        player5listofvalues[2] = ratingg;
    elif upgrade == "6":
        ratingg = player6listofvalues[2]
        ratingg = ratingg + 10;
        player6listofvalues[2] = ratingg;
    elif upgrade == "7":
        ratingg = player7listofvalues[2]
        ratingg = ratingg + 10;
        player7listofvalues[2] = ratingg;
    elif upgrade == "8":
        ratingg = player8listofvalues[2]
        ratingg = ratingg + 10;
        player8listofvalues[2] = ratingg;
    elif upgrade == "9":
        ratingg = player9listofvalues[2]
        ratingg = ratingg + 10;
        player9listofvalues[2] = ratingg;
    elif upgrade == "10":
        ratingg = player10listofvalues[2]
        ratingg = ratingg + 10;
        player10listofvalues[2] = ratingg;
    else:
        ratingg = player11listofvalues[2]
        ratingg = ratingg + 10;
        player11listofvalues[2] = ratingg;
value = True;
while value:
    draftoption();
    overallrating = player1listofvalues[2] + player2listofvalues[2] + player3listofvalues[2] + player4listofvalues[2] + player5listofvalues[2] + player6listofvalues[2] + player7listofvalues[2] + player8listofvalues[2] + player9listofvalues[2] + player10listofvalues[2] + player11listofvalues[2];
    overallrating = round(overallrating / rosternum);
    game = 0;
    wins = 0;
    losses = 0;
    ties = 0;
    genschedule();
    gameplay();
