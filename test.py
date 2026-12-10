import arhiplexpy

# Создание экземпляра модели
model = arhiplexpy.Model()

# Создание переменных
x1 = model.add_variable(0, 40, 1, arhiplexpy.variable_type.continuous, 'x1')
x2 = model.add_variable(0, arhiplexpy.kArhiplexInf, 2, arhiplexpy.variable_type.continuous, 'x2')
x3 = model.add_variable(0, arhiplexpy.kArhiplexInf, 3, arhiplexpy.variable_type.continuous, 'x3')
x4 = model.add_variable(2, 3, 1, arhiplexpy.variable_type.integer, 'x4')

# Добавление ограничений
model.add_constraint(-x1 + x2 + x3 + 10 * x4 <= 20, 'c1')
model.add_constraint(x1 - 3 * x2 + x3 <= 30, 'c2')
model.add_constraint(x2 - 3.5 * x4 == 0, 'c3')

# Направление оптимизации
model.set_objective_sense(arhiplexpy.objective_sense.minimize)

# Сохранить в формат LP, MPS
model.write_lp(file_name='model_lp.lp')
model.write_mps(file_name='model_mps.mps')