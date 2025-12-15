import schema
import box
import main_utils
import schema_utils

def init():
	schema_example = schema.constructor()

	bush_box = box.constructor(
     0,
     0,
     main_utils.get_width() - 1,
     main_utils.get_height() - 1,
     Entities.Bush,
     schema_utils.get_group_by_entity(Entities.Bush),
     main_utils.default_collect()
     )
	
	schema.add_box(schema_example, bush_box)

	return schema_example