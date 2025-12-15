import object_utils
import object_pool

object_name = "profit"

def constructor(entity_type, count):
	value = {
		"meta": object_utils.create_meta(object_pool.get_nextid(), object_name),
		"fields": {
			"entity_type": entity_type,
			"entity_count": count
		}
	}
	
	return value


def get_entity_type(object):
	object_utils.get_fields(object)["entity_type"]

def get_entity_count(object):
	object_utils.get_fields(object)["entity_count"]