import object_utils
import object_pool

object_name = "calculate_box"

def constructor(costs, profit):
	value = {
		"meta": object_utils.create_meta(object_pool.get_nextid(), object_name),
		"fields":
		{
			"costs": costs,
			"profit": profit
		}
	}

	return value

def add_cost(object, cost):
	get_costs(object).append(cost)

def set_profit(object, profit):
    object_utils.get_fields(object)["profit"] = profit

def get_costs(object):
	return object_utils.get_fields(object)["costs"]

def get_profit(object):
	return object_utils.get_fields(object)["profit"]