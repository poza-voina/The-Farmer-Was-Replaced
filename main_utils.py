current_x = 0
current_y = 0

def get_width():
	return get_world_size()

def get_height():
	return get_world_size()


def go_to_start():
	a = my_move(South)
	while a:
		a = my_move(South)
	
	a = my_move(West)
	while a:
		a = my_move(West)

def go_to_pos(x, y):
	global current_x
	global current_y

	while x > current_x:
		my_move(East)

	while x < current_x:
		my_move(West)
	
	while y > current_y:
		my_move(North)

	while y < current_y:
		my_move(South)

def seed_entity(entity, start_x, start_y, end_x, end_y, with_till=False):
	for x in range(start_x, end_x + 1):
		for y in range(start_y, end_y + 1):
			go_to_pos(x, y)
			if (with_till):
				till()
			plant(entity)

def seed_entity_by_even(entity, start_x, start_y, end_x, end_y, with_till=False):
	if start_x % 2 != 0:
		start_x += 1
	if start_y % 2 == 0:
		start_y += 1

	for x in range(start_x, end_x + 1, 2):
		for y in range(start_y, end_y + 1, 2):
			go_to_pos(x, y)
			if (with_till):
				till()
			plant(entity)

def my_move(direction):
	global current_x
	global current_y

	if direction == North and current_y + 1 < get_width():
		current_y += 1
		move(direction)
		return True
	elif direction == South and current_y > 0:
		current_y -= 1
		move(direction)
		return True
	elif direction == East and current_x + 1 < get_height():
		current_x += 1
		move(direction)
		return True
	elif direction == West and current_x > 0:
		current_x -= 1
		move(direction)
		return True
	else:
		return False

def scan(start_x=0, start_y=0, end_x=None, end_y=None):
	if (end_x == None):
		end_x = get_width() - 1
	if (end_y == None):
		end_y = get_height() - 1

	go_to_start()

	for x in range(start_x, end_x + 1):
		for y in range(start_y, end_y + 1):
			go_to_pos(x, y)
			if (can_harvest()):
				test = get_entity_type() 
				harvest()
				plant(test)

def default_collect(start_x=0, start_y=0, end_x=None, end_y=None):
	if (end_x == None):
		end_x = get_width() - 1
	if (end_y == None):
		end_y = get_height() - 1

	go_to_start()

	for x in range(start_x, end_x + 1):
		for y in range(start_y, end_y + 1):
			go_to_pos(x, y)
			if (can_harvest()):
				harvest()

def scan_deadpumpkeen(start_x=0, start_y=0, end_x=None, end_y=None):
	if (end_x == None):
		end_x = get_width() - 1
	if (end_y == None):
		end_y = get_height() - 1
	
	go_to_start()

	flag = False

	for x in range(start_x, end_x + 1):
		for y in range(start_y, end_y + 1):
			go_to_pos(x, y)
			if (get_entity_type() == Entities.Dead_Pumpkin):
				plant(Entities.Pumpkin)
				flag = True

	return flag

def scan_pumpkeen(start_x=0, start_y=0, end_x=None, end_y=None):
	if (end_x == None):
		end_x = get_width() - 1
	if (end_y == None):
		end_y = get_height() - 1
	
	go_to_start()

	isTest = scan_deadpumpkeen(start_x, start_y, end_x, end_y)

	while isTest:
		isTest = scan_deadpumpkeen(start_x, start_y, end_x, end_y)

	harvest()

	go_to_start()
	seed_entity(Entities.Pumpkin, start_x, start_y, end_x, end_y)
