def get_group_by_entity(entity):
	grasslandEntities = [Entities.Bush, Entities.Tree, Entities.Grass]
	soilEntities = [Entities.Carrot, Entities.Pumpkin]

	if (entity in grasslandEntities):
		return Grounds.Grassland
	if (entity in soilEntities):
		return Grounds.Soil