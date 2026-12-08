import FMTGameLoop # For game_loop() def

if __name__ == "__main__":
    # Start the full game loop
    FMTGameLoop.game_loop()

    #Add a check to fight_enemies_specified for int input to not crash on non-numeral input
    #Player level up shows up before enemy dead - adjust this to flip the order?
    #Make fight_enemies_specified take user input for specified loops
    #Change Fight until death to work up until x kills (to avoid infinite loop)
    #Add feedback on return in fight_enemies_specified and make sure non-ints cant be passed
    #Fix the loop in fight_enemies_specified starting another turn after finishing
    #fight_start_player_dead_prompt add input check (other input than 1 or 2)
    #change_turn_length add input check (other than non negative float, cap at some value)
    
    #Keep enemy enemy.spawn_random_enemy() at FMTEnemy and other locations in mind (should it be tied into death or no?)
    #Further work on a legitimate way to revive player
    #Add option to revive player for free/gold?
    #Add gear/attributes/something to adjust player stats
    #Local repo 5-12-2026