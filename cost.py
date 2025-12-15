import object_utils
import object_pool

object_name = "cost"

def constructor(item_type, count):
	value = {
		"meta": object_utils.create_meta(object_pool.get_nextid(), object_name),
		"fields": {
			"item_type": item_type,
			"entity_count": count
		}
	}
	
	return value

def get_item_type(object):
	object_utils.get_fields(object)["item_type"]

def get_entity_count(object):
	object_utils.get_fields(object)["entity_count"]

def minus(left_object, right_object):
	return constructor(get_item_type(left_object), get_cost(left_object) - get_cost(right_object))