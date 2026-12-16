import time

import arhiplexpy as ap

model = ap.Model()
model.set_dbl_param("time_limit", 360)
x = model.add_variable(0, 3, var_name="x")
y = model.add_variable(0, 8, var_name="y")
z = model.add_variable(0, 81, var_name="z")

model.add_general_constraint(x ** 3, y, "cube")
model.add_general_constraint((3 - x) ** 4, z, "criterion")
model.set_objective(z, ap.objective_sense.minimize)

start = time.time()
result = model.solve_remote(name_mapping_file="nlp1.map")
end = time.time()
print(f"solve_remote {end  - start}s")

print("x= ", result.get_variable_value(x))
print("y= ", result.get_variable_value(y))
print("Criterion value = ", result.get_objective_value())
