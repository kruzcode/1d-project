'''
Cohort Class: SC07 Team 7-12
Kruz Chan Jun Hao - 1011946
Reynard Yee Jing Hao - 1011897
Pandya Aydin Jusuf Abinaya - 1011272
'''
all_themes = ['immersive', 'thrill', 'sightseeing', 'relaxation']

ATTRACTIONS = [
     {
        "name": "Emperror's Quest",
        "theme": "immersive", "queue_time": "short",
        "height_restriction": "0-250 cm",
        "description": "Join Po on a trek through rapids, river pirates, magic and kung fu."
    }, 
    {
        "name": "Land of Awesomeness",
        "theme": "sightseeing", "queue_time": "short",
        "height_restriction": "0-250 cm",
        "description": "The Journey of the Dragon Warrior is a flume ride where guests fight Tian Sha."
    },
    {
        "name": "Alien Swirling Saucer",
        "theme": "relaxation", "queue_time": "short",
        "height_restriction": "0-250 cm",
        "description": "A carnival spinner ride!"
    },
    {
        "name": "Toy's Mania",
        "theme": "relaxation", "queue_time": "short",
        "height_restriction": "0-250 cm",
        "description": "A carnival spinner ride!"
    },
    {
        "name": "Mickey & Minnie's Runaway Railway",
        "theme": "immersive, sightseeing", "queue_time": "short",
        "height_restriction": "0-250 cm",
        "description": "A trackless dark ride that takes guests straight into a chaotic, colorful Mickey Mouse cartoon short."
    },
    {
        "name": "Mickey's Toontown",
        "theme": "sightseeing, relaxation", "queue_time": "short",
        "height_restriction": "0-250 cm",
        "description": "Stroll around Mickey's hometown."
    },
    {
        "name": "Sorcerer's Apprentice: Broomstick Brigade",
        "theme": "thrill, immersive", "queue_time": "medium",
        "height_restriction": "102-250 cm",
        "description": "A swinging suspended coaster where riders dodge overflowing water buckets and enchanted brooms inside Yen Sid's tower."
    },
    {
        "name": "Furious Five: Valley of Peace Coaster",
        "theme": "thrill, sightseeing", "queue_time": "long",
        "height_restriction": "102-250 cm",
        "description": "A high-flying launched coaster featuring near-miss elements and inversions themed around the acrobatic fighting styles of Tigress, Crane, Viper, Monkey, and Mantis."
    },
    {
        "name": "Kung Fu Panda: Journey of the Dragon Warrior",
        "theme": "sightseeing, relaxation, immersive", "queue_time": "medium",
        "height_restriction": "0-250 cm",
        "description": "A scenic indoor boat ride through the Jade Palace and the Spirit Realm as Po battles Kai."
    },
    {
        "name": "Buzz Lightyear's Star Command Drop",
        "theme": "thrill", "queue_time": "long",
        "height_restriction": "0-250 cm",
        "description": "A thrilling drop-tower ride where riders help Buzz launch into hyperspace to defend the Gamma Quadrant from Emperor Zurg."
    },
    {
        "name": "Mickey's PhilharMagic",
        "theme": "relaxation", "queue_time": "short",
        "height_restriction": "0-250 cm",
        "description": "A 3D musical film experience where Donald Duck steals Mickey's sorcerer hat, sending the audience tumbling through classic animated worlds."
    },
    {
        "name": "Slinky Dog Dash",
        "theme": "thrill, immersive, sightseeing", "queue_time": "medium",
        "height_restriction": "90-250 cm",
        "description": "A family coaster set in Andy's backyard where riders launch across tracks built from his Mega Coaster Play Kit."
    },
    {
        "name": "Toy Story Mania!",
        "theme": "immersive", "queue_time": "long",
        "height_restriction": "0-250 cm",
        "description": "An interactive 4D carnival-game attraction where riders wear 3D glasses and launch virtual darts, rings, and pies at targets."
    },
    {
        "name": "Steamboat Willie's River Race",
        "theme": "relaxation, sightseeing, thrill", "queue_time": "short",
        "height_restriction": "90-250 cm",
        "description": "A family-friendly water flume ride styled in classic 1928 black-and-white animation, complete with whistling steamboats and slapstick gags."
    },
    {
        "name": "Po's Noodle Bowl Spin",
        "theme": "relaxation, immersive", "queue_time": "medium",
        "height_restriction": "81-250 cm",
        "description": "A chill teacup-style flat ride set inside Mr. Ping's noodle shop, where oversized soup bowls spin and tilt to a lively kung fu soundtrack."
    },
    {
        "name": "Minnie's Moonlight Swing",
        "theme": "thrill, relaxation", "queue_time": "short",
        "height_restriction": "90-250 cm",
        "description": "A suspended swing ride that soars high above Toontown, then drifts gently back down under a canopy of twinkling stars."
    },
    {
        "name": "Woody's Roundup Rapids",
        "theme": "thrill, immersive, relaxation", "queue_time": "medium",
        "height_restriction": "102-250 cm",
        "description": "A lazy river winding through Andy's toy-filled bedroom that suddenly turns into splashy rapids when Woody and the gang round up the runaway toys."
    },
    {
        "name": "Dragon Warrior's Grand Adventure",
        "theme": "thrill, immersive, sightseeing, relaxation", "queue_time": "long",
        "height_restriction": "102-250 cm",
        "description": "A grand finale ride where Po, Woody and Mickey team up, gliding past Valley of Peace and Toontown sights before a thrilling final plunge and a calm cruise home."
    }
]