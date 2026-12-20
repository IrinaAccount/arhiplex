import time

import arhiplexpy



model = arhiplexpy.Model()
model.set_dbl_param("time_limit", 360)
# model.set_dbl_param("mip_rel_gap", 0.001)
model.set_int_param("multiprocess_max_process_count", 1)
# d = "РћРЁР‘РљРђ: Р—Р°РїРёСЃРё РІ СЃРµРєС†РёРё BOUNDS MPS СЃСЃС‹Р»Р°СЋС‚СЃСЏ РЅР° РЅРµСЃСѓС‰РµСЃС‚РІСѓСЋС‰СѓСЋ РїРµСЂРµРјРµРЅРЅСѓСЋ _1_13_DiscrepancyDiscrim_1"
# print(d.encode('cp1251').decode('utf8'))
#pgrepmodel.read("problem.lp")
model.read("problem.lp")

periods = list()

for i in range(0, model.get_variables_count()):
    varname = model.get_variable(i).get_name()
    parts = varname.split("_")
    if len(parts) > 2:
        continue
    t = parts[1]
    t = int(t)
    periods.append(t)

periods = set(periods)
print(periods)

sets = {}
for t in periods:
    sets[t] = []

for i in range(0, model.get_variables_count()):
    var = model.get_variable(i)
    varname = var.get_name()
    parts = varname.split("_")

    if len(parts) > 2:
        continue
    if "k" not in parts[0]:
        continue
    t = parts[1]
    t = int(t)
    sets[t].append(var)

print(sets[10])

group_id = []
group = []
for var in sets[0]:
    kn = var.get_name().split("_")[0]
    # if "k" not in kn:
    #     continue
    group_id.append(int(kn[1:]))
    group.append(kn)

print(f"vars: {group}_t",)
weights = group_id

print("sorted")
print(sorted(sets[0], key=lambda x: x.get_name()))

for t in sets:
    print(t," ", len(sets[t]))
    st = sorted(sets[t], key=lambda x: x.get_name())
    model.add_sos(2, st, weights, name=f"choice{t}")

print("calc")
start = time.time()
result = model.solve()
end = time.time()
print(f"solve_remote {end  - start}s")

print('is_mip', model.is_mip())
print("constraints", model.get_constraints_count())
start = time.time()
result = model.solve()
end = time.time()
print(f"solve_remote {end  - start}s")

print('is_mip', model.is_mip())
print("constraints", model.get_constraints_count())
print("variables", model.get_variables_count())
print("Objective:", result.get_objective_value())
print("Solve time:", result.get_solve_time())

result.write_solution('sos2.sol')