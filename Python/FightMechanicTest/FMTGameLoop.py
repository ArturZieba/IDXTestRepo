import math # For math.floor()
import time # For time()

import FMTEnemy # For Enemy() class
import FMTPlayer #  For Player() class

global turnlength # Initialize turnlength as global variable so that it can be used in different defs
turnlength = 0.5 # Float variable used to adjust time between attack turns (lower means faster, higher means slower - for example 0.5 means it takes 0.5s between turns, while 2.0 means it takes 2s between turns)

# Create initial Player and Enemy instances
playerinstance = FMTPlayer.Player()
enemyinstance = FMTEnemy.Enemy()

# Adjust turnlength value while the program is running
def change_turn_length():
    global turnlength
    print(f"Current turn length is: {turnlength}")
    userinput = input("\nInput desired turn length: ")
    print(" ")
    turnlength = float(userinput) # Change string from input to float to make sure it works with other defs using this variable
    print(f"\nTurn length set to: {turnlength}\n")

# Prints menu selection options
def print_menu_options():
    print("""REGULAR MENU                           DEBUG MENU
1 - Fight until death (up to 100 kils)  r - Revive player
2 - Fight specified number of enemies   g - Set current and maximum player health
3 - Fight one enemy                     n - Reroll current enemy
4 - Fight controlling each turn         t - Set turn length
5 - Player stats
6 - Enemy stats
7 - Exit
=====""")

# Revive player
def player_revive_paid():
    playerinstance.currenthealth = playerinstance.maximumhealth
    playerinstance.isalive = True

# Prompt that is displayed when attempting to start combat while the player is dead
def fight_start_player_dead_prompt():
    userinputplayerdeadselection = input("""Player is dead
1 - Revive for X gold with full Health
2 - Revive for free with half Health  

Choose a way to revive: """)
    print(" ")
    
    try: 
        userinputplayerdeadselection = int(userinputplayerdeadselection)
    except:
        print("Invalid input, please provide an integer\n")
        return
    
    # 1 - Revive with full health for a price
    if userinputplayerdeadselection == "1":
        player_revive_paid()
        print("""\nPaid X gold
Reviving with full Health\n""")
    # 2 - Revive for free with a penalty
    elif userinputplayerdeadselection == "2":
        player_revive_paid()
        playerinstance.currenthealth = math.floor(playerinstance.maximumhealth / 2)
        print("\nReviving with half Health\n")

# Turns when player's attackspeed is higher than the enemy's
def player_turn(turnlength, player, enemy):
    time.sleep(turnlength)
    player.attack(enemy)
    enemy.attack(player)
    print(" ")

# Turns when enemy's attackspeed is higher than the player's
def enemy_turn(turnlength, player, enemy):
    time.sleep(turnlength)
    enemy.attack(player)
    player.attack(enemy)
    print(" ")

# Turns when both the player and enemy attackspeed values are equal
def both_turn(turnlength, player, enemy):
    time.sleep(turnlength)
    player.attack(enemy)
    enemy.attack(player)
    print(" ")

# Run fight loop continuously until player dies (or a limit is reached) - player and enemy attacking based on their attack speed difference - ends on player death
def fight_until_death(turnlength, player, enemy):
    counter = 0 # Counter for enemy kills limit
    killslimit = 100 # Limit of enemy kills to be reached to stop the loop

    while True:
        while player.isalive & enemy.isalive:
            # First check if player or enemy have more than 0 currenthealth
            if enemy.currenthealth <= 0:
                counter += 1
                enemy.death(player)
                enemy.spawn_random_enemy()

            # Once kill counter reaches specified number exit the loop - safeguard against infinite loop
            if counter >= killslimit:
                return

            if player.currenthealth <= 0:
                enemy.spawn_random_enemy()
                player.death()
                return # Exit loop when player dies

            # If both the player and enemy remain alive then run turns based on their attackspeed
            if player.attackspeed > enemy.attackspeed:
                player_turn(turnlength, player, enemy)
            if player.attackspeed < enemy.attackspeed:
                enemy_turn(turnlength, player, enemy)
            if player.attackspeed == enemy.attackspeed:
                both_turn(turnlength, player, enemy)

# Run fight loop continuously for a specified number of enemies - player and enemy attacking based on their attack speed difference - ends on player death
def fight_enemies_specified(turnlength, player, enemy):
    counter = 0 # Counter for enemy kills limit
    killslimit = 2 # Limit of enemy kills to be reached to stop the loop

    userinput = input("\nType in how many enemies to fight (2 - 100): ")
    print(" ")
    try: 
        userinput = int(userinput)
    except:
        print("Invalid input, please provide an integer\n")
        return

    if(2 <= int(userinput) <= 100):
        killslimit = int(userinput) # Change string from input to integer to make sure it works with other defs using this variable
        print(f"\nEnemies to fight set to: {killslimit}\n")

        while True:
            while player.isalive & enemy.isalive & (counter < killslimit):
                # First check if player or enemy have more than 0 currenthealth
                if enemy.currenthealth <= 0:
                    counter += 1
                    enemy.death(player)
                    enemy.spawn_random_enemy()
                        
                # Once kill counter reaches specified number exit the loop
                if counter >= killslimit:
                    return

                if player.currenthealth <= 0:
                    enemy.spawn_random_enemy()
                    player.death()
                    return # Exit loop when player dies

                # If both the player and enemy remain alive then run turns based on their attackspeed
                if player.attackspeed > enemy.attackspeed:
                    player_turn(turnlength, player, enemy)
                if player.attackspeed < enemy.attackspeed:
                    enemy_turn(turnlength, player, enemy)
                if player.attackspeed == enemy.attackspeed:
                    both_turn(turnlength, player, enemy)
        return
    else:
        print("Invalid input, please provide a value between 2 and 100\n")
    return
    
# Run fight loop for one enemy - player and enemy attacking based on their attack speed difference - ends on player or enemy death
def fight_one_enemy(turnlength, player, enemy):
    while True:
        while player.isalive & enemy.isalive:
            # First check if player or enemy have more than 0 currenthealth
            if enemy.currenthealth <= 0:
                enemy.death(player)
                enemy.spawn_random_enemy()
                return # Exit loop when enemy dies
            if player.currenthealth <= 0:
                enemyinstance.spawn_random_enemy()
                player.death()
                return # Exit loop when player dies

            # If both the player and enemy remain alive then run turns based on their attackspeed
            if player.attackspeed > enemy.attackspeed:
                player_turn(turnlength, player, enemy)
            if player.attackspeed < enemy.attackspeed:
                enemy_turn(turnlength, player, enemy)
            if player.attackspeed == enemy.attackspeed:
                both_turn(turnlength, player, enemy)

# Run each turn manually - allow to exit, or continue fight at each turn
def fight_control_per_turn(player, enemy):
    print("Fight controlling each turn\n")

# Main game loop
def game_loop():
    while True:
        # Display menu selection options
        print_menu_options()

        # Input for the main menu option selection
        userinput = input("\nInput option chosen: ")
        print(" ")

        # 1 - Fight enemies until the player dies (up to a limit?)
        if userinput == "1":
            if playerinstance.isalive == True:
                fight_until_death(turnlength, playerinstance, enemyinstance)
            else:
                fight_start_player_dead_prompt()

        # 2 - Fight specified number of enemies
        elif userinput == "2":
            if playerinstance.isalive == True:
                fight_enemies_specified(turnlength, playerinstance, enemyinstance)
            else:
                fight_start_player_dead_prompt()

        # 3 - Fight one enemy
        elif userinput == "3":
            if playerinstance.isalive == True:
                fight_one_enemy(turnlength, playerinstance, enemyinstance)
            else:
                fight_start_player_dead_prompt()
            
        # 4 - Fight controlling each tuen
        elif userinput == "4":
            fight_control_per_turn(playerinstance, enemyinstance)
        
        # 5 - Player stats
        elif userinput == "5":
            playerinstance.info()
            
        # 6 - Enemy stats
        elif userinput == "6":
            enemyinstance.info()
            
        # 7 - Exit
        elif userinput == "7":
            print("Exitting script")
            break

        # r - Revive player
        elif userinput == "r":
            player_revive_paid()
            print("Revived player with current health set to maximum health\n")

        # g - Set current and maximum player health
        elif userinput == "g":
            userinput = input("\nInput desired player maximum health: ")
            print(" ")
            playerinstance.maximumhealth = int(userinput) # Change string from input to integer to avoid issues with value comparison
            playerinstance.currenthealth = playerinstance.maximumhealth
            print(f"Maximum health set to {userinput}\n")

        # n - Reroll current enemy
        elif userinput == "n":
            enemyinstance.spawn_random_enemy()
            print(f"Enemy rerolled to {enemyinstance.name}\n")

        # t - Set turn length
        elif userinput == "t":
            change_turn_length()

        # Input not listed is provided
        else:
            print(f"No {userinput} option, type in one of listed numbers")