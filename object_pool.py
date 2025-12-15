nextid = 0

objects = {}

def add_object(obj):
	objects[nextid](obj)
	nextid += 1
	return nextid - 1

def get_object(id):
	return objects[id]

def get_nextid():
	return nextid