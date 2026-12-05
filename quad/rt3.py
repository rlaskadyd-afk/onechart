import re,subprocess,html
films=[ # (label, expected year, candidates)
("Zulu",1964,["zulu"]),("The Ipcress File",1965,["ipcress_file"]),("Alfie",1966,["alfie_1966","1015316-alfie","alfie-1966","1008619-alfie","alfie_1966_"]),
("The Italian Job",1969,["italian_job_1969","the_italian_job_1969","1018178-italian_job","the_italian_job","italian_job_1969_"]),
("Get Carter",1971,["get_carter","get_carter_1971","1017337-get_carter","1013592-get_carter"]),
("Sleuth",1972,["1017376-sleuth","sleuth_1972","sleuth-1972","1013592-sleuth","sleuth_1972_"]),
("The Man Who Would Be King",1975,["man_who_would_be_king"]),("A Bridge Too Far",1977,["bridge_too_far"]),
("Dressed to Kill",1980,["dressed_to_kill_1980","1017364-dressed_to_kill","dressed_to_kill"]),
("Educating Rita",1983,["educating_rita"]),("Hannah and Her Sisters",1986,["hannah_and_her_sisters"]),("Mona Lisa",1986,["mona_lisa"]),
("Dirty Rotten Scoundrels",1988,["dirty_rotten_scoundrels"]),("Jaws: The Revenge",1987,["jaws_the_revenge"]),
("The Cider House Rules",1999,["cider_house_rules"]),("Little Voice",1998,["little_voice"]),
("Miss Congeniality",2000,["miss_congeniality"]),("Austin Powers in Goldmember",2002,["austin_powers_in_goldmember"]),
("The Quiet American",2002,["quiet_american","quiet_american_2002","1121846-quiet_american","the_quiet_american_2002"]),
("Batman Begins",2005,["batman_begins"]),("Children of Men",2006,["children_of_men"]),("The Prestige",2006,["prestige"]),
("Sleuth (2007)",2007,["sleuth_2007","1186805-sleuth","sleuth_2007_"]),("The Dark Knight",2008,["the_dark_knight"]),
("Inception",2010,["inception"]),("Harry Brown",2009,["harry_brown"]),("The Dark Knight Rises",2012,["the_dark_knight_rises"]),
("Now You See Me",2013,["now_you_see_me"]),("Interstellar",2014,["interstellar_2014"]),("Kingsman: The Secret Service",2014,["kingsman_the_secret_service"]),
("Youth",2015,["youth_2015"]),("Going in Style",2017,["going_in_style_2017"]),("Tenet",2020,["tenet"]),("The Great Escaper",2023,["the_great_escaper"]),
("The Muppet Christmas Carol",1992,["muppet_christmas_carol"]),("Secondhand Lions",2003,["secondhand_lions"]),("Cars 2",2011,["cars_2"]),
("The Swarm",1978,["the_swarm"]),("Last Orders",2001,["last_orders"]),("The Eagle Has Landed",1976,["the_eagle_has_landed","eagle_has_landed","eagle_has_landed_1976","1017271-eagle_has_landed"]),
("Battle of Britain",1969,["battle_of_britain"]),("Funeral in Berlin",1966,["funeral_in_berlin"]),("Without a Clue",1988,["without_a_clue"]),
("Noises Off",1992,["noises_off"]),("The Weather Man",2005,["weather_man"]),("Blame It on Rio",1984,["blame_it_on_rio"]),("Flawless",2007,["flawless_2007","1190888-flawless","flawless_2007_"]),
("Deathtrap",1982,["deathtrap"]),("Victory",1981,["victory","victory_1981","escape_to_victory","1015320-victory"]),
("The Fourth Protocol",1987,["fourth_protocol"]),("Is Anybody There?",2008,["is_anybody_there","is_anybody_there_"]),("Mr. Destiny",1990,["mr_destiny"]),
]
for lab,yr,cs in films:
    ok=False
    for s in cs:
        r=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",f"https://www.rottentomatoes.com/m/{s}"],capture_output=True,text=True).stdout
        c=re.search(r'"criticsScore":\{"averageRating":"([\d.]*)"[^}]*?"reviewCount":(\d+)[^}]*?"scorePercent":"(\d+)%"',r)
        a=re.search(r'"audienceScore":\{[^}]*?"scorePercent":"(\d+)%"',r)
        y=re.search(r'"dateCreated":"(\d{4})',r); caine='"name":"Michael Caine"' in r or 'Michael Caine' in r[:200000] and re.search(r'"actor"[^]]{0,4000}Michael Caine',r)
        if c and a:
            yy=int(y.group(1)) if y else None
            print(f"{lab} [{yr}] -> {s} | year {yy} | crit {c.group(3)} (n={c.group(2)}) aud {a.group(1)} | caineInActors={bool(caine)} {'OK' if yy==yr else 'YEARMISMATCH'}"); ok=True; break
    if not ok: print(lab,yr,"-> none")
