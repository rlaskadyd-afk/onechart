import re,subprocess,json,sys,html
slugs="""zulu_1964 the_ipcress_file alfie_1966 the_italian_job get_carter sleuth_1972 the_man_who_would_be_king a_bridge_too_far dressed_to_kill_1980 deathtrap educating_rita hannah_and_her_sisters dirty_rotten_scoundrels jaws_the_revenge batman_begins the_prestige the_dark_knight inception interstellar the_dark_knight_rises the_cider_house_rules miss_congeniality austin_powers_in_goldmember children_of_men kingsman_the_secret_service youth_2015 now_you_see_me the_muppet_christmas_carol secondhand_lions harry_brown the_quiet_american cars_2 tenet the_swarm the_great_escaper going_in_style_2017 the_quiet_american_2002 batman_begins last_orders the_wilby_conspiracy sleuth_2007 the_hand_1981 the_island_1980 surrender_1987 mona_lisa_1986 little_voice noises_off_1992 the_weather_man shiner_2000 get_carter_2000 harry_and_walter_go_to_new_york funeral_in_berlin the_eagle_has_landed the_black_windmill play_dirty the_destructors_1974 pulp_1972 the_wrong_box billion_dollar_brain battle_of_britain_1969 hurry_sundown the_fourth_protocol without_a_clue blame_it_on_rio victory_1981 the_romantic_englishwoman sweet_liberty the_holcroft_covenant""".split()
seen=set()
for s in slugs:
    if s in seen: continue
    seen.add(s)
    r=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",f"https://www.rottentomatoes.com/m/{s}"],capture_output=True,text=True).stdout
    if len(r)<5000: print(s,"MISSING"); continue
    c=re.search(r'"criticsScore":\{"averageRating":"([\d.]*)"[^}]*?"reviewCount":(\d+)[^}]*?"scorePercent":"(\d+)%"',r)
    a=re.search(r'"audienceScore":\{[^}]*?"scorePercent":"(\d+)%"',r)
    t=re.search(r'<meta property="og:title" content="([^"]*)"',r)
    cast="Michael Caine" in r
    print(s,"|",html.unescape(t.group(1)) if t else None,"| crit",c.group(3) if c else None,"n",c.group(2) if c else None,"| aud",a.group(1) if a else None,"| caine",cast)
