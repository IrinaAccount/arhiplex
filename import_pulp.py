import pulp

# Загрузка модели из файла и указание направления оптимизации (LpMinimize или LpMaximize)
variables, model = pulp.LpProblem.fromMPS("model2test.mps", sense=pulp.LpMinimize)

# Решение задачи
model.solve()
