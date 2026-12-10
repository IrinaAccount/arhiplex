import time

import arhiplexpy



model = arhiplexpy.Model()
model.set_dbl_param("time_limit", 360)
# d = "РћРЁР‘РљРђ: Р—Р°РїРёСЃРё РІ СЃРµРєС†РёРё BOUNDS MPS СЃСЃС‹Р»Р°СЋС‚СЃСЏ РЅР° РЅРµСЃСѓС‰РµСЃС‚РІСѓСЋС‰СѓСЋ РїРµСЂРµРјРµРЅРЅСѓСЋ _1_13_DiscrepancyDiscrim_1"
# print(d.encode('cp1251').decode('utf8'))
model.read("model1test.mps")

start = time.time()
result = model.solve_remote(name_mapping_file="model1test.map")
end = time.time()
print(f"solve_remote {end  - start}s")

print('is_mip', model.is_mip())
print("constraints", model.get_constraints_count())
print("variables", model.get_variables_count())
print("Objective:", result.get_objective_value())
print("Solve time:", result.get_solve_time())

result.write_solution('50.sol')