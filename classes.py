

# creating class for character
class Character:
    def __init__(self, health, exp, attack, energy, inventory, username, level, money):
        self.health = health
        self.exp = exp
        self.attack = attack
        self.energy = energy
        self.inventory = inventory
        self.username = username
        self.level = level
        self.money = money

    # Getter methods for interaction with the class when initialized
    def get_health():
        pass
    
    def get_level():
        pass
    
    def get_exp():
        pass
    
    def get_attack():
        pass
    
    def get_username():
        pass


    def gain_exp(self, exp_amount):
        self.exp += exp_amount

    def take_damage(self, damage_amount):
        self.health -= damage_amount
    
