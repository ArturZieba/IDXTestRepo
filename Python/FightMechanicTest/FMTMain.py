import FMTGameLoop # For game_loop() def

if __name__ == "__main__":
    # Start the full game loop
    FMTGameLoop.game_loop()

    #Investigate input try block blocking revive statement (string from input display?)
    #Split player_revive_paid into gold and free versions so that the health is subtracted implicitly in the def rather than in another def after the base revive
    #Player level up shows up before enemy dead - adjust this to flip the order?
    #fight_start_player_dead_prompt add input check (other input than 1 or 2)
    #change_turn_length add input check (other than non negative float, cap at some value)
    #Round 50% gold cost for revive up to avoid going from 1 gold to 0 etc,
    #Add a way to fight_until_death to stop with some input
    
    #Further work on a legitimate way to revive player
    #Add gear/attributes/something to adjust player stats
    
    #Local repo 29-12-2026