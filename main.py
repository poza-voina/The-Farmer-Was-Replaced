# from builtins import *
from main_utils import *
import schema_examples
import schema
# scan()

clear()

schema.run(schema_examples.all_bush_schema.init())

# schema_examples.all_grass_schema.start()

# while True:
	# schema_examples.all_grass_schema.start(8)
	# schema_examples.all_bush_schema.start(4)
	# schema_examples.all_carrot_schema.start(2)
	# schema_examples.all_pumpkeen_schema.start(1)



# seed_entity(Entities.Bush, 0, 0, 2, height - 1)
# seed_entity(Entities.Bush, 0, 0, width - 1, height - 1)
# seed_entity(Entities.Carrot, 0, 0, width - 1, height - 1, True)

# seed_entity(Entities.Pumpkin, 0, 0, width - 1, height - 1, True)

# while True:
# 	scan()
# 	# scan_pumpkeen()