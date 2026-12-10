import time

import pulp

# Загрузка модели из файла и указание направления оптимизации (LpMinimize или LpMaximize)
variables, model = pulp.LpProblem.fromMPS("mps/model2test.mps", sense=pulp.LpMinimize)
start = time.time()
# Решение задачи
model.solve()
end = time.time()
print(f"solve_remote {end  - start}s")