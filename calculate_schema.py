import object_utils
import object_pool

object_name = "calculate_schema"

def constructor():
	value = {
		"meta": object_utils.create_meta(object_pool.get_nextid(), object_name),
		"fields":
		{
			"box_calculation_results": []
		}
	}

	return value


def add_box_calculation_results(object, result):
    get_box_calculation_results(object).append(result)

def get_box_calculation_results(object):
    return object_utils.get_fields(object)["box_calculation_results"]