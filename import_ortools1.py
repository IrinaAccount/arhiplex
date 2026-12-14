import os
import time
from ortools.linear_solver.python import model_builder
import pulp as pl
import numpy as np
from ortools.linear_solver import pywraplp

class SolveMe():
    path = os.path.dirname(__file__)
    mps_path = f'{path}/50.mps'
    model = model_builder.ModelBuilder()
    model.import_from_mps_file(mps_path)
    solver = model_builder.ModelSolver('SCIP')

    # solver = model_builder.ModelSolver('CLP')
    start = time.time()
    # solver.solve(model)
    end = time.time()
    print(f'time: {solver.wall_time}')
    print(end - start)

    print(model.name)
    print(solver.objective_value)
    # for variable in model.variables:
    #     print(f'{variable.name} = {solver.solution_value(variable)}')
    print("End")

    variables = {}
    __model__ = pywraplp.Solver.CreateSolver("CBC")  #GLOP,CLP, CBC


    vars = model.get_variables()
    v = vars[0]

    #Variable(index=0, lb=0, ub=1e+08, is_integral=0, name='_0_QTranOpt_1')
    #v.objective_coefficient(10)
    print("write vars")
    for v in vars:
        lb = v.lower_bound
        ub = v.upper_bound
        is_integer = v.is_integral
        name = v.name
        cat = "Integer" if is_integer else "Continuous" # Binary
        coeff = v.objective_coefficient

        if is_integer:
            variables[v.index] = __model__.IntVar(lb, ub, name, )
        else:
            variables[v.index] = __model__.NumVar(lb, ub, name, )

    goal = 0

    for v in vars:
        lb = v.lower_bound
        ub = v.upper_bound
        is_integer = v.is_integral
        name = v.name
        cat = "Integer" if is_integer else "Continuous"
        coeff = v.objective_coefficient

        goal += coeff * variables[v.index]

    constr = model.get_linear_constraints()
    c = constr[0]
    print("write constr")
    for cons in constr:
        left = 0
        coeff = c._LinearConstraint__helper.constraint_coefficients(cons.index)
        indices = c._LinearConstraint__helper.constraint_var_indices(cons.index)
        ub = cons.upper_bound
        lb = cons.lower_bound
        for j, ind in enumerate(indices):
            left += coeff[j] * variables[ind]
        if ub == lb:
            __model__.Add(left == ub,)
        elif lb == -np.inf:
            __model__.Add(left <= ub,)
        elif ub == np.inf:
            __model__.Add(left >= lb,)
        else:
            print("error")

    __model__.Minimize(goal)
    start = time.time()
    status = __model__.Solve()
    end = time.time()
    print(f"solve_remote {end  - start}s")
    print(status)

    # solver = GLPK(msg = 0)
    print("start calc")
    if status == pywraplp.Solver.OPTIMAL:
        print(status)
        print("Solution:")
        print("Objective value =", __model__.Objective().Value())
        print('name()', 'solution_value()', 'reduced_cost()')
        # for v in __model__.variables():
        #     if v.solution_value() > 0:
        #         print(v.name(), v.solution_value())
        #     #print(v.name(), v.solution_value(), v.reduced_cost())
        #     # print(str('index()'), 'c.name()', 'c.dual_value()')
        #     # for c in solver.constraints():
        #     #   print(str(c.index()), c.name(), c.dual_value())
    else:
        print("The problem does not have an optimal solution.")

    print("\nAdvanced usage:")
    print("Problem solved in %f milliseconds" % __model__.wall_time())
    print("Problem solved in %d iterations" % __model__.iterations())
    # __model__.writeMPS("model1test.mps")

    # file = model.export_to_mps_string(False)
    # with open("demofile.mps", "w") as f:
    #   f.write(file)



def main():
    print("Start")
    SolveMe