import os
import time
from ortools.linear_solver.python import model_builder
import pulp as pl
import numpy as np

class SolveMe():
    path = os.path.dirname(__file__)
    mps_path = f'{path}/mps/model2test.mps'
    model = model_builder.ModelBuilder()
    model.import_from_mps_file(mps_path)
    solver = model_builder.ModelSolver('SCIP')

    # solver = model_builder.ModelSolver('CLP')
    start = time.time()
    solver.solve(model)
    end = time.time()
    print(f'time: {solver.wall_time}')
    print('time',end - start)

    print(model.name)
    print(solver.objective_value)
    # for variable in model.variables:
    #     print(f'{variable.name} = {solver.solution_value(variable)}')
    print("End")