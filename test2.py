import arhiplexpy as ap
model = ap.Model()
# переменные: (нижняя граница, верхняя граница, коэфф. в ЦФ, тип, имя)
x = model.add_variable(0.0, ap.kArhiplexInf, 1.0, ap.variable_type.continuous, "x")
y = model.add_variable(0.0, 10.0, 2.0, ap.variable_type.continuous, "y")
# ограничения
model.add_constraint(x + y >= 3, "c1")
model.add_constraint(x - y == 1, "c2")
# направление оптимизации и запуск
model.set_objective_sense(ap.objective_sense.minimize)
result = model.solve()
# интерпретация результата
if result.get_solve_result() == ap.solve_result.success:
    print("Статус:", result.get_solution_status())
    print("Цель:", result.get_objective_value())
    print("x =", result.get_variable_value(x))
    print("y =", result.get_variable_value(y))