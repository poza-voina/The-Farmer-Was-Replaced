def create_meta(id, object_type):
	return {
		"id": id,
		"type": object_type
	}

def get_meta(object):
	return object["meta"]

def get_fields(object):
	return object["fields"]