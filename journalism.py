def create_article(gmname, gmlast, playername, playerlast, teamname, source, articlenumber, authorfirst, authorlast):
    global sources;
    if articlenumber == 0:
        print("---------------------------------")
        print("Source: " + source)
        print("\n \nNewest Poll Says that Majority of Fans Think that the " + teamname + " Stink\n")
        print("By " + authorfirst + " " + authorlast + "\n")
        print("The majority of the public likely has voted this since none of them support their coach, " + gmname + " " + gmlast + ". They think he/she sucks, he/she is the worst possible general manager that the franchise has ever had, and they think he/she should be fried immediately. These fans also think they should trade " + playername + " " + playerlast + ". \n")
        print("If you think there is a spelling error in this article, call us at 1-234-567-8910.")
    elif articlenumber == 1:
        print("---------------------------------")
        print("Source: " + source)
        print("\n \n" + teamname + " Player " + playername + " " + playerlast + " says that \"It's Been a Dream\" Playing in this League\n")
        print("By " + authorfirst + " " + authorlast + "\n")
        print(teamname + " Player " + playername + " " + playerlast + " recently said in an interview with " + source + " that he couldn't believe that he got in this league. He had had a hard time trying to get in, but he said it was worth it in the end.\n")
    elif articlenumber == 2:
        print("---------------------------------")
        print("Source: " + source)
        print("\n \n" + playername + " " + playerlast + " of the " + teamname + " says he is considering retirement")
        print("By " + authorfirst + " " + authorlast + "\n")
        print(playername + " " + playerlast + " says he might retire soon. Why is that a big deal? " + playername + " " + playerlast + " is one of the oldest players in the league, at 39! Earlier he had said that he was going to play for at least 3 more years, but now he is looking to change his mind. Either way, only time will tell.")