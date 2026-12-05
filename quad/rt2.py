import re,subprocess,html
cand={
"Zulu":["zulu","zulu_1964"],"The Ipcress File":["ipcress_file","the_ipcress_file_1965"],"Alfie (1966)":["alfie","alfie_1966"],
"The Italian Job (1969)":["italian_job","the_italian_job_1969","1018178-italian_job"],"Get Carter":["get_carter","get_carter_1971","1017309-get_carter"],
"Sleuth (1972)":["sleuth","sleuth_1972"],"The Man Who Would Be King":["man_who_would_be_king","1017394-man_who_would_be_king"],
"A Bridge Too Far":["bridge_too_far","a_bridge_too_far_1977"],"Dressed to Kill":["dressed_to_kill","dressed_to_kill_1980"],
"The Prestige":["prestige_2006","the_prestige_2006","prestige"],"Interstellar":["interstellar_2014","interstellar"],
"Cider House Rules":["cider_house_rules","the_cider_house_rules_1999"],"Muppet Christmas Carol":["muppet_christmas_carol","the_muppet_christmas_carol_1992"],
"Quiet American":["quiet_american","the_quiet_american_2002"],"Sleuth 2007":["sleuth_2007","sleuth_2007_"],"Mona Lisa":["mona_lisa","mona_lisa_1986"],
"Eagle Has Landed":["eagle_has_landed","the_eagle_has_landed_1976"],"Wrong Box":["wrong_box","the_wrong_box_1966"],"Battle of Britain":["battle_of_britain","battle_of_britain_1969"],
"Noises Off":["noises_off","noises_off_1992"],"Weather Man":["weather_man","the_weather_man"],"Pulp":["pulp","pulp_1972"],"Fourth Protocol":["fourth_protocol","the_fourth_protocol"],
"Victory":["victory","victory_1981","escape_to_victory"],"Hand":["hand","the_hand_1981"],"Shiner":["shiner","shiner_2000"],"Black Windmill":["black_windmill","the_black_windmill"],
"Play Dirty":["play_dirty","play_dirty_1969"],"Hurry Sundown":["hurry_sundown","hurry_sundown_1967"],"Romantic Englishwoman":["romantic_englishwoman","the_romantic_englishwoman"],
"Holcroft Covenant":["holcroft_covenant","the_holcroft_covenant"],"Wilby":["wilby_conspiracy","the_wilby_conspiracy"],"Surrender":["surrender","surrender_1987"],"Destructors":["destructors","the_destructors"],
"Jaws 4":["jaws_the_revenge"],"Get Carter 2000":["get_carter_2000"],"Austin Powers Goldmember":["austin_powers_in_goldmember"],"Miss C 2":["miss_congeniality_2_armed_and_fabulous"],
"Batman v?":["the_dark_knight"],"Last Orders":["last_orders"],"Education":["flawless_2007","flawless"],"Is Anybody There":["is_anybody_there"],"Harry Brown":["harry_brown"],
"Mr Destiny":["mr_destiny"],"Bewitched":["bewitched"],"Children of Men":["children_of_men"],"Kingsman 2":["kingsman_the_golden_circle"],"Hannah":["hannah_and_her_sisters"],
"Dune? no":["alfie_2004"],"Secret Agent":["the_statement"],"Asylum":["asylum"],"Journey to Mysterious Island":["journey_2_the_mysterious_island"],"Gnomeo":["gnomeo_and_juliet"],
"Shock to the System":["a_shock_to_the_system"],"Mr Peabody":[],"Ashes":["is_anybody_there"],"Sherlock Gnomes":[],"Cars2":["cars_2"],"Dark Knight Rises":["the_dark_knight_rises"],
}
for k,v in cand.items():
    for s in v:
        r=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",f"https://www.rottentomatoes.com/m/{s}"],capture_output=True,text=True).stdout
        c=re.search(r'"criticsScore":\{"averageRating":"([\d.]*)"[^}]*?"reviewCount":(\d+)[^}]*?"scorePercent":"(\d+)%"',r)
        a=re.search(r'"audienceScore":\{[^}]*?"scorePercent":"(\d+)%"',r)
        t=re.search(r'<meta property="og:title" content="([^"]*)"',r); y=re.search(r'"dateCreated":"(\d{4})',r)
        if c and a:
            print(k,"->",s,"|",html.unescape(t.group(1)) if t else None,y.group(1) if y else None,"| crit",c.group(3),"n",c.group(2),"| aud",a.group(1)); break
    else: print(k,"-> none")
