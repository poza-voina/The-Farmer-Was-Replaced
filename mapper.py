def entity_to_item_or_default(entity):
	if (entity == Entities.Cactus):
		return Items.Cactus
	if (entity == Entities.Carrot):
		return Items.Carrot
	if (entity == Entities.Pumpkin):
		return Items.Pumpkin
	if (entity == Entities.Bush or entity == Entities.Tree):
		return Items.Wood
	if (entity == Entities.Grass):
		return Items.Hay
	else:
		quick_print("[error] entity not found")
		return None

def item_to_entity_or_default(item):
	if (item == Items.Cactus):
		return [Entities.Cactus]
	if (item == Entities.Carrot):
		return [Items.Carrot]
	if (item == Items.Pumpkin):
		return Entities.Pumpkin
	if (item == Items.Wood):
		return [Entities.Bush, Entities.Tree]
	if (item == Items.Hay):
		return Entities.Grass
	else:
		quick_print("[error] item not found")
		return None

def get_cost_type_entity_type(entity):
	if (entity == Entities.Bush or entity == Entities.Grass):
		return None
	elif (entity == Entities.Carrot):
		return [Items.Hay, Items.Wood]
	elif (entity == Entities.Pumpkin or entity == Entities.Dead_Pumpkin):
		return [Items.Carrot]
	else:
		quick_print("[error] entity not found")
		return None