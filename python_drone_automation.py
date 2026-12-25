#clear()
def iseven(n):
	return n % 2 == 0
def isodd(n):
	return n % 2 == 1


'''This code is for a game called "The Farmer Was Replaced" and in it you can you python scripts to automate drone behavior to harvest crops on a grid.
So I figured I would include it in my portfolio because even though not actual python functions in real python, it does use python with their own built in 
#functions for the game and still showcases that I can put into practice what I have learned with python and automation'''
while True:
	for i in range(get_world_size()):
		move(East)
		for i in range(get_world_size()):
			if get_pos_x()<=0:
				if can_harvest():
					harvest()
				if get_ground_type() != Grounds.Soil:
					till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x()<=3:
				if can_harvest():
					harvest()
					if iseven(get_pos_y()) and isodd(get_pos_x()) or isodd(get_pos_y()) and iseven(get_pos_x()):
						plant(Entities.Tree)
						#use_item(Items.Fertilizer)
					else:
						plant(Entities.Bush)
						#use_item(Items.Fertilizer)
				move(North)
			elif get_pos_x()<=5:
				if can_harvest():
					harvest()
				move(North)