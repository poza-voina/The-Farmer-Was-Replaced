import schema
import box
import main_utils
import schema_utils

def start(count_iter=None):
	init()
	produce(count_iter)

def init():
	# schema_example = schema.constructor()

	# box_for_pumpkeen = box.constructor(0, 0, main_utils.get_width() - 1, main_utils.get_height() - 1, Entities.Pumpkin, schema_utils.get_group_by_entity(Entities.Pumpkin))

	# schema.add_box(schema_example, box_for_pumpkeen)

	# schema.seed(schema_example)
	pass

def schema_scan():
	return main_utils.scan()

def produce(count_iter=None):
	if count_iter != None:
		for i in range(count_iter):
			schema_scan()
	else:
		while True:
			schema_scan()