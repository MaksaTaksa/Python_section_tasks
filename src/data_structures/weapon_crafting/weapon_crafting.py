from typing import Dict, List


def find_most_expensive_weapons(inventory: Dict[str, int], blueprints: Dict[str, Dict]) -> List[str]:
    avl_prices = {}
    for tool, material_list_n_prices in blueprints.items():
        for material in material_list_n_prices["materials"]:
                if material not in inventory.keys():
                    break 
                if inventory[material] < material_list_n_prices["materials"][material]:
                    break
        else: 
            if (price:= blueprints[tool]["price"]) in avl_prices:
                avl_prices[price].append(tool)
            else:
                avl_prices[price] = [tool]
        print(avl_prices)
    if avl_prices:
        return avl_prices[(max(avl_prices.keys()))]
    else: 
        return []

