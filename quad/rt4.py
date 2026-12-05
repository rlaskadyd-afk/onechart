import re,subprocess,html,json
films=[ # label, year, slug, label shown
("Zulu",1964,"zulu"),("The Ipcress File",1965,"ipcress_file"),("Alfie",1966,"1000581-alfie"),("The Italian Job",1969,"1038613-italian_job"),
("Get Carter",1971,"1076721-get_carter"),("Sleuth",1972,"1019196-sleuth"),("The Man Who Would Be King",1975,"man_who_would_be_king"),
("A Bridge Too Far",1977,"bridge_too_far"),("The Swarm",1978,"the_swarm"),("Deathtrap",1982,"deathtrap"),("Educating Rita",1983,"educating_rita"),
("Blame It on Rio",1984,"blame_it_on_rio"),("Hannah and Her Sisters",1986,"hannah_and_her_sisters"),("Mona Lisa",1986,"mona_lisa"),
("Jaws: The Revenge",1987,"jaws_the_revenge"),("Dirty Rotten Scoundrels",1988,"dirty_rotten_scoundrels"),("Without a Clue",1988,"without_a_clue"),
("Mr. Destiny",1990,"mr_destiny"),("The Muppet Christmas Carol",1992,"muppet_christmas_carol"),("Noises Off",1992,"noises_off"),
("Little Voice",1998,"little_voice"),("The Cider House Rules",1999,"cider_house_rules"),("Miss Congeniality",2000,"miss_congeniality"),
("Austin Powers in Goldmember",2002,"austin_powers_in_goldmember"),("Last Orders",2001,"last_orders"),("Secondhand Lions",2003,"secondhand_lions"),
("Batman Begins",2005,"batman_begins"),("The Weather Man",2005,"weather_man"),("Children of Men",2006,"children_of_men"),("The Prestige",2006,"prestige"),
("The Dark Knight",2008,"the_dark_knight"),("Harry Brown",2009,"harry_brown"),("Inception",2010,"inception"),("Cars 2",2011,"cars_2"),
("The Dark Knight Rises",2012,"the_dark_knight_rises"),("Now You See Me",2013,"now_you_see_me"),("Interstellar",2014,"interstellar_2014"),
("Kingsman",2014,"kingsman_the_secret_service"),("Youth",2015,"youth_2015"),("Going in Style",2017,"going_in_style_2017"),("Tenet",2020,"tenet"),("The Great Escaper",2023,"the_great_escaper"),
("Gnomeo & Juliet",2011,"gnomeo_and_juliet"),("Kingsman: The Golden Circle",2017,"kingsman_the_golden_circle"),
]
out=[]
for lab,yr,s in films:
    r=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",f"https://www.rottentomatoes.com/m/{s}"],capture_output=True,text=True).stdout
    c=re.search(r'"criticsScore":\{"averageRating":"([\d.]*)"[^}]*?"reviewCount":(\d+)[^}]*?"scorePercent":"(\d+)%"',r)
    a=re.search(r'"audienceScore":\{[^}]*?"scorePercent":"(\d+)%"',r)
    if c and a: out.append(dict(label=lab,year=yr,slug=s,crit=int(c.group(3)),n=int(c.group(2)),aud=int(a.group(1))))
    else: print("MISSING",lab)
json.dump(out,open("caine_rt.json","w"),indent=1)
for o in out: print(o)
