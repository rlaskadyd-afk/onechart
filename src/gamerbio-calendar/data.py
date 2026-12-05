# (year, chip label, wikipedia page title for cross-check)
F = {}
F["mario"] = [
 (1985,"SMB","Super_Mario_Bros."),(1986,"Lost Levels","Super_Mario_Bros.:_The_Lost_Levels"),
 (1988,"SMB 2","Super_Mario_Bros._2"),(1988,"SMB 3","Super_Mario_Bros._3"),
 (1989,"Land","Super_Mario_Land"),(1990,"World","Super_Mario_World"),(1992,"Land 2","Super_Mario_Land_2:_6_Golden_Coins"),
 (1996,"Mario 64","Super_Mario_64"),(2002,"Sunshine","Super_Mario_Sunshine"),(2006,"New SMB","New_Super_Mario_Bros."),
 (2007,"Galaxy","Super_Mario_Galaxy"),(2009,"NSMB Wii","New_Super_Mario_Bros._Wii"),(2010,"Galaxy 2","Super_Mario_Galaxy_2"),
 (2011,"3D Land","Super_Mario_3D_Land"),(2012,"NSMB 2","New_Super_Mario_Bros._2"),(2012,"NSMB U","New_Super_Mario_Bros._U"),
 (2013,"3D World","Super_Mario_3D_World"),(2017,"Odyssey","Super_Mario_Odyssey"),(2023,"Wonder","Super_Mario_Bros._Wonder")]
F["kart"] = [
 (1992,"Super Kart","Super_Mario_Kart"),(1996,"Kart 64","Mario_Kart_64"),(2001,"Super Circuit","Mario_Kart:_Super_Circuit"),
 (2003,"Double Dash","Mario_Kart:_Double_Dash"),(2005,"Kart DS","Mario_Kart_DS"),(2008,"Kart Wii","Mario_Kart_Wii"),
 (2011,"Kart 7","Mario_Kart_7"),(2014,"Kart 8","Mario_Kart_8"),(2017,"8 Deluxe","Mario_Kart_8_Deluxe"),(2025,"Kart World","Mario_Kart_World")]
F["zelda"] = [
 (1986,"Zelda","The_Legend_of_Zelda_(video_game)"),(1987,"Link II","Zelda_II:_The_Adventure_of_Link"),
 (1991,"Link to Past","The_Legend_of_Zelda:_A_Link_to_the_Past"),(1993,"Link's Awak.","The_Legend_of_Zelda:_Link's_Awakening"),
 (1998,"Ocarina","The_Legend_of_Zelda:_Ocarina_of_Time"),(2000,"Majora","The_Legend_of_Zelda:_Majora's_Mask"),
 (2001,"Oracle","The_Legend_of_Zelda:_Oracle_of_Seasons_and_Oracle_of_Ages"),(2002,"Wind Waker","The_Legend_of_Zelda:_The_Wind_Waker"),
 (2004,"Minish Cap","The_Legend_of_Zelda:_The_Minish_Cap"),(2006,"Twilight","The_Legend_of_Zelda:_Twilight_Princess"),
 (2007,"Phantom","The_Legend_of_Zelda:_Phantom_Hourglass"),(2009,"Spirit Tracks","The_Legend_of_Zelda:_Spirit_Tracks"),
 (2011,"Skyward","The_Legend_of_Zelda:_Skyward_Sword"),(2013,"Link Between","The_Legend_of_Zelda:_A_Link_Between_Worlds"),
 (2017,"Breath Wild","The_Legend_of_Zelda:_Breath_of_the_Wild"),(2023,"Tears Kingdom","The_Legend_of_Zelda:_Tears_of_the_Kingdom"),
 (2024,"Echoes","The_Legend_of_Zelda:_Echoes_of_Wisdom"),(2026,"Ocarina remake","The_Legend_of_Zelda:_Ocarina_of_Time_(2026_video_game)")]
F["poke"] = [
 (1996,"Red/Green/Blue","Pok%C3%A9mon_Red,_Blue,_and_Yellow"),(1998,"Yellow","Pok%C3%A9mon_Yellow"),(1999,"Gold/Silver","Pok%C3%A9mon_Gold_and_Silver"),
 (2000,"Crystal","Pok%C3%A9mon_Crystal"),(2002,"Ruby/Sapphire","Pok%C3%A9mon_Ruby_and_Sapphire"),
 (2004,"FireRed/LeafGreen","Pok%C3%A9mon_FireRed_and_LeafGreen"),(2004,"Emerald","Pok%C3%A9mon_Emerald"),
 (2006,"Diamond/Pearl","Pok%C3%A9mon_Diamond_and_Pearl"),(2008,"Platinum","Pok%C3%A9mon_Platinum"),
 (2009,"HeartGold/SoulSilver","Pok%C3%A9mon_HeartGold_and_SoulSilver"),(2010,"Black/White","Pok%C3%A9mon_Black_and_White"),
 (2012,"Black 2/White 2","Pok%C3%A9mon_Black_2_and_White_2"),(2013,"X/Y","Pok%C3%A9mon_X_and_Y"),
 (2014,"Omega Ruby/Alpha Sapphire","Pok%C3%A9mon_Omega_Ruby_and_Alpha_Sapphire"),(2016,"Sun/Moon","Pok%C3%A9mon_Sun_and_Moon"),
 (2017,"Ultra Sun/Moon","Pok%C3%A9mon_Ultra_Sun_and_Ultra_Moon"),(2018,"Let's Go","Pok%C3%A9mon:_Let's_Go,_Pikachu!_and_Let's_Go,_Eevee!"),
 (2019,"Sword/Shield","Pok%C3%A9mon_Sword_and_Shield"),(2021,"Brilliant Diamond","Pok%C3%A9mon_Brilliant_Diamond_and_Shining_Pearl"),
 (2022,"Legends Arceus","Pok%C3%A9mon_Legends:_Arceus"),(2022,"Scarlet/Violet","Pok%C3%A9mon_Scarlet_and_Violet"),(2025,"Legends Z-A","Pok%C3%A9mon_Legends:_Z-A")]
F["smash"] = [
 (1999,"Smash 64","Super_Smash_Bros._(video_game)"),(2001,"Melee","Super_Smash_Bros._Melee"),(2008,"Brawl","Super_Smash_Bros._Brawl"),
 (2014,"3DS / Wii U","Super_Smash_Bros._for_Nintendo_3DS_and_Wii_U"),(2018,"Ultimate","Super_Smash_Bros._Ultimate")]
F["ac"] = [
 (2001,"Animal Crossing","Animal_Crossing_(video_game)"),(2005,"Wild World","Animal_Crossing:_Wild_World"),(2008,"City Folk","Animal_Crossing:_City_Folk"),
 (2012,"New Leaf","Animal_Crossing:_New_Leaf"),(2020,"New Horizons","Animal_Crossing:_New_Horizons")]
F["ff"] = [(1987,"I","Final_Fantasy_(video_game)"),(1988,"II","Final_Fantasy_II"),(1990,"III","Final_Fantasy_III"),(1991,"IV","Final_Fantasy_IV"),
 (1992,"V","Final_Fantasy_V"),(1994,"VI","Final_Fantasy_VI"),(1997,"VII","Final_Fantasy_VII"),(1999,"VIII","Final_Fantasy_VIII"),
 (2000,"IX","Final_Fantasy_IX"),(2001,"X","Final_Fantasy_X"),(2002,"XI","Final_Fantasy_XI"),(2006,"XII","Final_Fantasy_XII"),
 (2009,"XIII","Final_Fantasy_XIII"),(2010,"XIV","Final_Fantasy_XIV"),(2016,"XV","Final_Fantasy_XV"),(2023,"XVI","Final_Fantasy_XVI")]
F["dq"] = [(1986,"I","Dragon_Quest_(video_game)"),(1987,"II","Dragon_Quest_II"),(1988,"III","Dragon_Quest_III"),(1990,"IV","Dragon_Quest_IV"),
 (1992,"V","Dragon_Quest_V"),(1995,"VI","Dragon_Quest_VI"),(2000,"VII","Dragon_Quest_VII"),(2004,"VIII","Dragon_Quest_VIII"),
 (2009,"IX","Dragon_Quest_IX"),(2012,"X","Dragon_Quest_X"),(2017,"XI","Dragon_Quest_XI")]
F["sf"] = [(1987,"SF","Street_Fighter_(video_game)"),(1991,"SF II","Street_Fighter_II"),(1995,"Alpha","Street_Fighter_Alpha"),
 (1997,"SF III","Street_Fighter_III"),(2008,"SF IV","Street_Fighter_IV"),(2016,"SF V","Street_Fighter_V"),(2023,"SF 6","Street_Fighter_6")]
F["re"] = [(1996,"RE","Resident_Evil_(1996_video_game)"),(1998,"RE 2","Resident_Evil_2"),(1999,"RE 3","Resident_Evil_3:_Nemesis"),
 (2000,"Code Veronica","Resident_Evil_%E2%80%93_Code:_Veronica"),(2002,"REmake","Resident_Evil_(2002_video_game)"),(2002,"Zero","Resident_Evil_Zero"),
 (2005,"RE 4","Resident_Evil_4"),(2009,"RE 5","Resident_Evil_5"),(2012,"RE 6","Resident_Evil_6"),(2017,"RE 7","Resident_Evil_7:_Biohazard"),
 (2019,"RE 2 remake","Resident_Evil_2_(2019_video_game)"),(2020,"RE 3 remake","Resident_Evil_3_(2020_video_game)"),
 (2021,"Village","Resident_Evil_Village"),(2023,"RE 4 remake","Resident_Evil_4_(2023_video_game)"),(2026,"Requiem","Resident_Evil_Requiem")]
F["mh"] = [(2004,"MH","Monster_Hunter_(video_game)"),(2006,"MH 2","Monster_Hunter_2"),(2008,"Freedom Unite","Monster_Hunter_Freedom_Unite"),
 (2009,"Tri","Monster_Hunter_Tri"),(2010,"Portable 3rd","Monster_Hunter_Portable_3rd"),(2013,"MH 4","Monster_Hunter_4"),
 (2015,"Generations","Monster_Hunter_Generations"),(2018,"World","Monster_Hunter:_World"),(2021,"Rise","Monster_Hunter_Rise"),(2025,"Wilds","Monster_Hunter_Wilds")]
F["gta"] = [(1997,"GTA","Grand_Theft_Auto_(video_game)"),(1999,"GTA 2","Grand_Theft_Auto_2"),(2001,"GTA III","Grand_Theft_Auto_III"),
 (2002,"Vice City","Grand_Theft_Auto:_Vice_City"),(2004,"San Andreas","Grand_Theft_Auto:_San_Andreas"),(2008,"GTA IV","Grand_Theft_Auto_IV"),
 (2013,"GTA V","Grand_Theft_Auto_V"),(2026,"GTA VI","Grand_Theft_Auto_VI")]
F["tekken"] = [(1994,"Tekken","Tekken_(video_game)"),(1995,"Tekken 2","Tekken_2"),(1997,"Tekken 3","Tekken_3"),(1999,"Tag","Tekken_Tag_Tournament"),
 (2001,"Tekken 4","Tekken_4"),(2004,"Tekken 5","Tekken_5"),(2007,"Tekken 6","Tekken_6"),(2011,"Tag 2","Tekken_Tag_Tournament_2"),
 (2015,"Tekken 7","Tekken_7"),(2024,"Tekken 8","Tekken_8")]
