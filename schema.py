import object_pool
import box
import object_utils
import calculate_box

object_name = "schema"

def constructor():
	value = {
		"meta": 
		{
			"id": object_pool.get_nextid(),
			"type": object_name
		},
		"fields":
		{
			"boxes": []
		}
	}

	return value

def add_box(object, box):
	get_boxes(object).append(box)

def seed(object):
	for item in get_boxes(object):
		box.seed(item)

def collect(object):
	for item in get_boxes(object):
		box.collect(item)

def next_iter(object):
    seed(object)
    collect(object)

def next_iter_with_calculate(object):
    boxes = get_boxes(object)
    costs = []
    profits = []
    calculate_data = []

    for item in boxes:
        costs.append(box.calculate_costs_with_run(item))

    for item in boxes:
        profits.append(box.calculate_profit_with_run(item))
    
    for i in range(len(costs)):
        calculate_data.append(calculate_box.constructor(costs[i], profits[i]))
        
    return calculate_data

def get_boxes(object):
	return object_utils.get_fields(object)["boxes"]

def run(object, count_iter=None):
	if count_iter != None:
		for i in range(count_iter):
			next_iter(object)
	else:
		while True:
			next_iter(object)

def run_with_calculate(object, count_iter=None):
	if count_iter != None:
		for i in range(count_iter):
			next_iter_with_calculate(object)
	else:
		while True:
			next_iter_with_calculate(object)