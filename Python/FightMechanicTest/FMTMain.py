import FMTGameLoop # For game_loop() def

if __name__ == "__main__":
    # Start the full game loop
    FMTGameLoop.game_loop()

    #Player level up shows up before enemy dead - adjust this to flip the order?
    #Make fight_enemies_specified take user input for specified loops
    #Change Fight until death to work up until x kills (to avoid infinite loop)
    #Add feedback on return in fight_enemies_specified and make sure non-ints cant be passed
    #Change check of userinput in fight_enemies_specified for only range of integers 1 - 100
    #Fix the loop in fight_enemies_specified starting another turn after finishing
    
    #Keep enemy enemy.spawn_random_enemy() at FMTEnemy and other locations in mind (should it be tied into death or no?)
    #Further work on a legitimate way to revive player
    #Add option to revive player for free/gold?
    #Add gear/attributes/something to adjust player stats
    #Local repo 5-12-2026