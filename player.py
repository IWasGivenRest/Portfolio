import classes

# initialize new character named IWasGivenRest, passing arguements to have inital values for new character stats.
player1 = classes.Character(100, 0, 10, 20, 0, "IWasGivenRest", 1, 100)



print("Player Stats: ", player1.health, player1.exp, player1.attack, player1.energy, player1.inventory, player1.username, player1.level, player1.money)

def player_stats():
    pass

# demo of how I might interact with the new character if they gained exp in a battle and printing the results.
#print(IWasGivenRest.exp)

#IWasGivenRest.gain_exp(5)

#print(IWasGivenRest.exp)