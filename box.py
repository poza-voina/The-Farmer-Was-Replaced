import mapper
import object_pool
import main_utils
import object_utils
import cost
import calculate_box

object_name = "field"

def constructor(start_x, start_y, end_x, end_y, entity_type, typeLand, collect_func):
	value = {
		"meta": 
		{
			"id": object_pool.get_nextid(),
			"type": object_name
		},
		"fields":
		{
			"rect": [start_x, start_y, end_x, end_y],
			"type": entity_type,
			"typeLand": typeLand,
			"collect_func": collect_func,
		}
	}

	return value

def seed(object):
	rect = get_rect(object)

	start_x = rect[0]
	start_y = rect[1]
	end_x = rect[2]
	end_y = rect[3]

	type = get_type(object)

	for x in range(start_x, end_x + 1):
		for y in range(start_y, end_y + 1):
			main_utils.go_to_pos(x, y)
			if (get_typeLand(object) == Grounds.Soil and get_ground_type() != Grounds.Soil):
				till()
			if (get_typeLand(object) == Grounds.Grassland and get_ground_type() != Grounds.Grassland):
				till()
			plant(type)

def collect(object):
	get_collect_func(object)()

def calculate_with_run(object):
    costs = calculate_costs_with_run(object)
    profits = calculate_profit_with_run(object)

    return calculate_box.constructor(costs, profits)

def calculate_costs_with_run(object):
	cost_types = mapper.get_cost_type_entity_type(get_type(object))
	costs_before = []
	costs_after = []

	for item in cost_types:
		costs_before.append(cost.constructor(item, num_items(item)))

	seed(object)

	for item in cost_types:
		costs_after.append(cost.constructor(item, num_items(item)))
	
	for i in range(len(costs_before)):
		costs_before[i] = cost.minus(costs_before[i] - costs_after[i])
	
	return costs_before

def calculate_profit_with_run(object):
	type_item = mapper.entity_to_item_or_default(get_entity_type(object))
	before = num_items(type_item)
	collect(object)
	after = num_items(type_item)
	return after - before

def get_rect(object):
	return object_utils.get_fields(object)["rect"]

def get_type(object):
	return object_utils.get_fields(object)["type"]

def get_typeLand(object):
	return object_utils.get_fields(object)["typeLand"]

def get_collect_func(object):
	return object_utils.get_fields(object)["collect_func"]