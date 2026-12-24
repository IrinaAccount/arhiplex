
import time

import arhiplexpy as ap
import numpy as np

class Edge:
    def __init__(self, id, n):
        self.id = id
        self.name = n
        self.edges_from = []
        self.edges_to = []


class Node:
    def __init__(self, id, n):
        self.id = id
        self.name = n
        self.edges_to = []
        self.edges_from = []

edges = []
edges.append(Edge(0, "Богандинская-Долгодеревенская"))#"Богандинская=Долгодеревенская"
edges.append(Edge(1, "Долгодеревенская-Карталы"))#"Долгодеревенская=Карталы"
edges.append(Edge(2, "Карталы-Домбаровская"))#"Карталы=Домбаровская"

edges.append(Edge(3, "Оренбургская-76-Самара"))#"Оренбургская-76=Самара"
edges.append(Edge(4, "Оренбургская-76-Александров-Гай-76"))#"Оренбургская-76=Александров-Гай-76"

edges.append(Edge(5, "Оренбургская-76-Домбаровская"))#"Оренбургская-76=Домбаровская"

edges.append(Edge(6, "Домбаровская-ГИС Домбаровка"))#"Домбаровская=ГИС Домбаровка"

edges.append(Edge(7, "Долгодеревенская-Полянская"))#"Долгодеревенская=Полянская"
edges.append(Edge(8, "Башкортостан-Карталы"))#"Башкортостан=Карталы"

edges.append(Edge(9, "Нижняя Тура-Долгодеревенская"))#"Нижняя Тура=Долгодеревенская"
edges.append(Edge(10, "Оренбургская-76-Башкортостан(вых)"))#"Оренбургская-76=Башкортостан(вых)"
edges.append(Edge(11, "Нижняя Тура-Долгодеревенская(рев)"))#"Нижняя Тура=Долгодеревенская"
edges.append(Edge(12, "Башкортостан-Карталы(рев)"))#"Башкортостан=Карталы"
edges.append(Edge(13, "Оренбургская-76-Домбаровская(рев)"))#"Оренбургская-76=Домбаровская"


consumption = {}
e = list(filter(lambda x: x.id == 0, edges))[0]
consumption[e] = 12.4 # "Богандинская=Долгодеревенская"
e = list(filter(lambda x: x.id == 1, edges))[0]
consumption[e] = 21.8 # Долгодеревенская=Карталы
e = list(filter(lambda x: x.id == 2, edges))[0]
consumption[e] = 15.7 # Карталы=Домбаровская
e = list(filter(lambda x: x.id == 3, edges))[0]
consumption[e] = -0.28-0.65 + 1.1 # Оренбургская-76=Самара
e = list(filter(lambda x: x.id == 4, edges))[0]
consumption[e] = 0.1# Оренбургская-76=Александров-Гай-76
e = list(filter(lambda x: x.id == 7, edges))[0]
consumption[e] = 2.2 # "Долгодеревенская=Полянская"
e = list(filter(lambda x: x.id == 8, edges))[0]
consumption[e] = 12.8 # Карталы=Башкортостан
e = list(filter(lambda x: x.id == 9, edges))[0]
consumption[e] = 41.1 # Нижняя Тура=Долгодеревенская
e = list(filter(lambda x: x.id == 10, edges))[0]
consumption[e] = 0.3 # Оренбургская-76=Башкортостан(вых)
e = list(filter(lambda x: x.id == 13, edges))[0]
consumption[e] = 5.2# Оренбургская-76-Домбаровская(рев)

length = {}
e = list(filter(lambda x: x.id == 0, edges))[0]
length[e] = 267 # "Богандинская=Долгодеревенская"
e = list(filter(lambda x: x.id == 1, edges))[0]
length[e] = 234.9 # Долгодеревенская=Карталы
e = list(filter(lambda x: x.id == 2, edges))[0]
length[e] = 236 # Карталы=Домбаровская
e = list(filter(lambda x: x.id == 3, edges))[0]
length[e] = 251 # Оренбургская-76=Самара
e = list(filter(lambda x: x.id == 4, edges))[0]
length[e] = 410.6# Оренбургская-76=Александров-Гай-76
e = list(filter(lambda x: x.id == 7, edges))[0]
length[e] = 112 # "Долгодеревенская=Полянская"
e = list(filter(lambda x: x.id == 8, edges))[0]
length[e] = 154 # Карталы=Башкортостан
e = list(filter(lambda x: x.id == 9, edges))[0]
length[e] = 341 # Нижняя Тура=Долгодеревенская
e = list(filter(lambda x: x.id == 10, edges))[0]
length[e] = 96.5 # Оренбургская-76=Башкортостан(вых)
e = list(filter(lambda x: x.id == 13, edges))[0]
length[e] = 289.4# Оренбургская-76-Домбаровская(рев)

nodes = []

nodes.append(Node(0, "Богандинская"))
e = list(filter(lambda x: x.id == 0, edges))[0]
nodes[-1].edges_from.append(e)

nodes.append(Node(1, "Долгодеревенская"))
e = list(filter(lambda x: x.id == 0, edges))[0]
nodes[-1].edges_to.append(e)
e = list(filter(lambda x: x.id == 7, edges))[0]
nodes[-1].edges_from.append(e)
e = list(filter(lambda x: x.id == 1, edges))[0]
nodes[-1].edges_from.append(e)
e = list(filter(lambda x: x.id == 9, edges))[0]
nodes[-1].edges_to.append(e)
e = list(filter(lambda x: x.id == 11, edges))[0]
nodes[-1].edges_from.append(e)


nodes.append(Node(2, "Карталы"))
e = list(filter(lambda x: x.id == 1, edges))[0]
nodes[-1].edges_to.append(e)
e = list(filter(lambda x: x.id == 8, edges))[0]
nodes[-1].edges_to.append(e)
e = list(filter(lambda x: x.id == 2, edges))[0]
nodes[-1].edges_from.append(e)
e = list(filter(lambda x: x.id == 12, edges))[0]
nodes[-1].edges_from.append(e)

nodes.append(Node(3, "Домбаровская"))
e = list(filter(lambda x: x.id == 2, edges))[0]
nodes[-1].edges_to.append(e)
e = list(filter(lambda x: x.id == 5, edges))[0]
nodes[-1].edges_to.append(e)
e = list(filter(lambda x: x.id == 6, edges))[0]
nodes[-1].edges_from.append(e)
e = list(filter(lambda x: x.id == 13, edges))[0]
nodes[-1].edges_from.append(e)

nodes.append(Node(4, "Оренбургская-76"))
e = list(filter(lambda x: x.id == 3, edges))[0]
nodes[-1].edges_from.append(e)
e = list(filter(lambda x: x.id == 4, edges))[0]
nodes[-1].edges_from.append(e)
e = list(filter(lambda x: x.id == 5, edges))[0]
nodes[-1].edges_from.append(e)
e = list(filter(lambda x: x.id == 10, edges))[0]
nodes[-1].edges_from.append(e)
e = list(filter(lambda x: x.id == 13, edges))[0]
nodes[-1].edges_to.append(e)

nodes.append(Node(5, "Самара"))
e = list(filter(lambda x: x.id == 3, edges))[0]
nodes[-1].edges_to.append(e)

nodes.append(Node(6, "Александров-Гай-76"))
e = list(filter(lambda x: x.id == 4, edges))[0]
nodes[-1].edges_to.append(e)

nodes.append(Node(7, "ГИС Домбаровка"))
e = list(filter(lambda x: x.id == 6, edges))[0]
nodes[-1].edges_to.append(e)

nodes.append(Node(8, "Полянская"))
e = list(filter(lambda x: x.id == 7, edges))[0]
nodes[-1].edges_to.append(e)

nodes.append(Node(9, "Башкортостан"))
e = list(filter(lambda x: x.id == 8, edges))[0]
nodes[-1].edges_from.append(e)
e = list(filter(lambda x: x.id == 12, edges))[0]
nodes[-1].edges_to.append(e)

nodes.append(Node(10, "Нижняя Тура"))
e = list(filter(lambda x: x.id == 9, edges))[0]
nodes[-1].edges_from.append(e)
e = list(filter(lambda x: x.id == 11, edges))[0]
nodes[-1].edges_to.append(e)

nodes.append(Node(11, "Башкортостан(вых)"))
e = list(filter(lambda x: x.id == 10, edges))[0]
nodes[-1].edges_to.append(e)


borders = {}

n = list(filter(lambda x: x.id == 6, nodes))[0]
borders[n] = 24.3 #"Александров-Гай-76"
n = list(filter(lambda x: x.id == 7, nodes))[0]
borders[n] = 11.9 # "Домбаровская"
n = list(filter(lambda x: x.id == 0, nodes))[0]
borders[n] = -105- 2.9 + 1.4 # "боганд"+измен запаса  + неб потреб
n = list(filter(lambda x: x.id == 5, nodes))[0]
borders[n] = 5.3 # "Самара"
n = list(filter(lambda x: x.id == 8, nodes))[0]
borders[n] = 15.8 # "Полянская"
n = list(filter(lambda x: x.id == 9, nodes))[0]
borders[n] = -0.95 # "Башкортостан"
n = list(filter(lambda x: x.id == 10, nodes))[0]
borders[n] = -29.3 # "Нижняя Тура"

supply = {}
n = list(filter(lambda x: x.id == 4, nodes))[0]
supply[n] = 43.2-0.8-6.38 - 0.7 # "Оренбург"


mdl = ap.Model()
mdl.set_dbl_param("time_limit", 360)

varsb = {}
varse = {}
for i in range(len(edges)):
    v = mdl.add_variable(0, 1e6, var_name=f'flow_b_{i}')
    varsb[edges[i]] = v
    v = mdl.add_variable(0, 1e6, var_name=f'flow_e_{i}')
    varse[edges[i]] = v

disbp = {}
disbm = {}
for i in range(len(nodes)):
    v = mdl.add_variable(0, 1e6, var_name=f'disbp_{i}')
    disbp[nodes[i]] = v
    vm = mdl.add_variable(0, 1e6, var_name=f'disbm_{i}')
    disbm[nodes[i]] = vm

for n in range(len(nodes)):
    right = 0
    if nodes[n] in supply:
        right -= supply[nodes[n]]
    if nodes[n] in borders:
        right += borders[nodes[n]]
    left = 0
    for e in nodes[n].edges_to:
        left += varse[e]
    for e in nodes[n].edges_from:
        left -= varsb[e]
    left += disbm[nodes[n]]
    left -= disbp[nodes[n]]
    mdl.add_constraint(left == right, f"balance{n}")

for e in range(len(edges)-3):
    left = varsb[edges[e]] - varse[edges[e]]
    right = 0
    if edges[e] in consumption:
        right += consumption[edges[e]]

    if e == 9:
        e1 = 11
        left += varsb[edges[e1]] - varse[edges[e1]]

        if edges[e1] in consumption:
            right += consumption[edges[e1]]
    if e == 8:
        e1 = 12
        left += varsb[edges[e1]] - varse[edges[e1]]

        if edges[e1] in consumption:
            right += consumption[edges[e1]]
    if e == 5:
        e1 = 13
        left += varsb[edges[e1]] - varse[edges[e1]]

        if edges[e1] in consumption:
            right += consumption[edges[e1]]
    mdl.add_constraint(left == right, f"balance edge{e}")

goal = 0
for n in range(len(nodes)):
    goal += disbm[nodes[n]]
    goal += disbp[nodes[n]]

for e in range(len(edges)):
    if edges[e] in length:
        goal += 1e-5 * length[edges[e]] * (varsb[edges[e]] + varse[edges[e]])
    else:
        goal += 1e-5 * sum(length.values())/len(length) * (varsb[edges[e]] + varse[edges[e]])

# Направление оптимизации
mdl.set_objective_sense(ap.objective_sense.minimize)

mdl.set_objective(expr= goal, sense=ap.objective_sense.minimize)

start = time.time()
result = mdl.solve()
end = time.time()
print(f"solve_remote {end  - start}s")

# Вывод получившегося результата
if result.get_solve_result() == ap.solve_result.success:
 if (result.get_solution_status() == ap.solution_status.optimal or \
    result.get_solution_status() == ap.solution_status.feasible):
    print(f'Status problem: {result.get_solve_result()}')
    print(f'Objective value: {result.get_objective_value()}')
    print(f'TIME: {result.get_solve_time()} s')
    # print(f'Solution vector: {result.get_solution_vector()}')

 else:
    print(f'Status process: {result.get_solve_result()}')
print("Criterion value = ", result.get_objective_value())

print('disb+')
for n in range(len(nodes)):
    if result.get_variable_value(disbp[nodes[n]]) > 0:
        print(f"{nodes[n].name} {result.get_variable_value(disbp[nodes[n]])}")

print('disb-')
for n in range(len(nodes)):
    if result.get_variable_value(disbm[nodes[n]]) > 0:
        print(f"{nodes[n].name} {result.get_variable_value(disbm[nodes[n]])}")

print('edge')
for e in range(len(edges)):
    print(f"{edges[e].name} {result.get_variable_value(varsb[edges[e]])-result.get_variable_value(varse[edges[e]])} {result.get_variable_value(varsb[edges[e]])}-{result.get_variable_value(varse[edges[e]])}")


for b in borders:
    borders[b] = borders[b] + result.get_variable_value(disbp[b]) - result.get_variable_value(disbm[b])

for n in supply:
    supply[n] = supply[n] - result.get_variable_value(disbp[n]) + result.get_variable_value(disbm[n])

result.write_solution("out.sol")

coeff = {}
# новые ,посчитвнные по максимальному потоку из АСТРы
e = list(filter(lambda x: x.id == 0, edges))[0]
coeff[e] = 4.04276E-07 # Сургут-Долгод

e = list(filter(lambda x: x.id == 1, edges))[0]
coeff[e] = 5.3875E-07 # Долгод-Карталы

e = list(filter(lambda x: x.id == 7, edges))[0]
coeff[e] = 2.89703E-06 # Долгод-Уфа Поляна

e = list(filter(lambda x: x.id == 9, edges))[0]
coeff[e] = 5.16821E-07 # Долгод-Югорск

e = list(filter(lambda x: x.id == 2, edges))[0]
coeff[e] = 1.3655E-06 # Карталы-Домбаровка

e = list(filter(lambda x: x.id == 3, edges))[0]
coeff[e] = 9.04629E-05 # Оренб-Самара

e = list(filter(lambda x: x.id == 4, edges))[0]
coeff[e] = 1.83015E-05 # Оренб-Екатер 75

e = list(filter(lambda x: x.id == 5, edges))[0]
coeff[e] = 6.36068E-05 # Домбаровка-Оренб

e = list(filter(lambda x: x.id == 13, edges))[0]
coeff[e] = 6.36068E-05 # Домбаровка-Оренб (рев)

e = list(filter(lambda x: x.id == 6, edges))[0]
coeff[e] = 6.94444E-06 # Домбаровка-ГИС Домбаровка

e = list(filter(lambda x: x.id == 11, edges))[0]
coeff[e] = 5.16821E-07 # Долгод-Югорск

e = list(filter(lambda x: x.id == 9, edges))[0]
coeff[e] = 5.16821E-07 # Долгод-Югорск(рев)

# stub data
e = list(filter(lambda x: x.id == 12, edges))[0]
coeff[e] = 6.94444E-06 # Башкортостан-Карталы(рев)

e = list(filter(lambda x: x.id == 8, edges))[0]
coeff[e] = 6.94444E-06 # Башкортостан-Карталы

n = len(edges)
## TTR sol
# x0 = [varsb[e].varValue for e in edges] + [varse[e].varValue for e in edges] + [0] + [0]
x0 = [result.get_variable_value(varsb[e]) for e in edges] + [result.get_variable_value(varse[e]) for e in edges] \
+ [0 for e in nodes]+ [0 for e in nodes] +[0]


mdl = ap.Model("nlp")
mdl.set_dbl_param("time_limit", 360)

varsbn = {}
varsen = {}
for i in range(len(edges)):
    v = mdl.add_variable(0, 1e6, var_name=f'flow_b_{i}')
    varsbn[edges[i]] = v
    v = mdl.add_variable(0, 1e6, var_name=f'flow_e_{i}')
    varsen[edges[i]] = v

disbpn = {}
disbmn = {}
for i in range(len(nodes)):
    v = mdl.add_variable(0, 1e6, var_name=f'disbp_{i}')
    disbpn[nodes[i]] = v
    vm = mdl.add_variable(0, 1e6, var_name=f'disbm_{i}')
    disbmn[nodes[i]] = vm

z = {}
for i in range(len(edges)):
    right = 0
    if edges[i] in consumption:
        right += consumption[edges[i]]
    v = mdl.add_variable(right, 1.05*right, var_name=f'flow_aux_{i}')#right>0
    z[edges[i]] = v

relax = {}
for i in range(len(edges)):
    right = 0
    if edges[i] in consumption:
        right += coeff[edges[e]] * varsb[edges[e]] * varsb[edges[e]] * varsb[edges[e]]
    v = mdl.add_variable(0, right, var_name=f'flow_aux_{i}')#right>0
    relax[edges[i]] = v

total_sn = 1.12
var_sn =  mdl.add_variable(-np.inf, -total_sn, var_name=f'sn_aux_{i}')
fl_rest1 = mdl.add_variable(-np.inf, 2.93*1.05, var_name=f'sn_aux_{1}')
fl_rest2 = mdl.add_variable(-np.inf, 0.95*1.05, var_name=f'sn_aux_{2}')
fl_rest3 = mdl.add_variable(-np.inf, 0*1.05, var_name=f'sn_aux_{3}')

prodpn = {}
for i in range(1):
    v = mdl.add_variable(0, 1e6, var_name=f"prod{i}")
    prodpn[i] = v

def objective(varsb, disbp, disbm, prodp):
    goal_cube = 0
    for e in edges:
        if e in coeff:
            goal_cube += coeff[e] * varsb[e] * varsb[e] * varsb[e]
            goal_cube += relax[edges[e]]
    for n in nodes:
        goal_cube += 1e-5 * (disbp[n] + disbm[n])
    goal_cube += 1e-3 * prodp[0]
    
    return goal_cube


def sn(varsb):
    goal_cube = 0
    for e in edges:
        if e in coeff:
            goal_cube += coeff[e] * varsb[e] * varsb[e] * varsb[e]
    return goal_cube

goal = mdl.add_variable(0, 1e4, var_name="goal")

goal_cube = objective(varsbn, disbpn, disbmn, prodpn)
stn = sn(varsb)

mdl.add_general_constraint(goal_cube, goal, "criterion")
mdl.set_objective(goal, ap.objective_sense.minimize)

varsb_sol = x0[:len(varsb)]
varse_sol = x0[len(varsb):2*len(varsb)]
disbp_sol = x0[len(varsb)*2:len(varsb)*2+len(disbp)]
disbm_sol = x0[len(varsb)*2+len(disbp):len(varsb)*2+2*len(disbp)]
prodp_sol = x0[len(varsb)*2+2*len(disbp):len(x0)]
x0 += [coeff[edges[e]] * (varsb_sol[e] ** 3) for e in range(len(edges)) if e in coeff[edges[e]]]
relax_sol = [coeff[edges[e]] * (varsb_sol[e] ** 3) for e in range(len(edges)) if e in coeff[edges[e]]]

varsb_sol = dict(list(zip(edges, varsb_sol)))
varse_sol = dict(list(zip(edges, varse_sol)))
disbp_sol = dict(list(zip(nodes, disbp_sol)))
disbm_sol = dict(list(zip(nodes, disbm_sol)))
prodp_sol = dict(list(zip([0], prodp_sol)))
relax_sol = dict(list(zip(edges, relax_sol)))

goal_x0 = objective(varsb_sol, disbp_sol, disbm_sol, prodp_sol)
print('goal(x0)', goal_x0)

sn_0 = sn(varsb_sol)
print('sn(x0)', sn_0)


def constraints(varsb, varse, disbp, disbm, relax, debug=False):
    cons = []
    for n in range(len(nodes)):
        right = 0
        if nodes[n] in supply:
            right -= supply[nodes[n]]
        if nodes[n] in borders:
            right += borders[nodes[n]]
        left = 0
        for e in nodes[n].edges_to:
            left += varse[e]
        for e in nodes[n].edges_from:
            left -= varsb[e]
        if n == 0:
            left += disbp[nodes[n]]
            #left -= disbm[nodes[n]]
        if not debug:
            cons.append(mdl.add_constraint(left == right, f"bal_n{n}"))
        else:
            cons.append(left - right)

    for e in range(len(edges)-3):
        left = varsb[edges[e]] - varse[edges[e]]
        if edges[e] in coeff:
            left -= coeff[edges[e]] * varsb[edges[e]] * varsb[edges[e]] * varsb[edges[e]]
            left += relax[edges[e]]
        right = 0
        if edges[e] in consumption:
            right += consumption[edges[e]]
        if e == 9:
            e1 = 11
            left += varsb[edges[e1]] - varse[edges[e1]]
            if edges[e1] in coeff:
                left -= coeff[edges[e1]] * varsb[edges[e1]] * varsb[edges[e1]] * varsb[edges[e1]]
                left = relax[edges[e1]]
            if edges[e1] in consumption:
                right += consumption[edges[e1]]
        if e == 8:
            e1 = 12
            left += varsb[edges[e1]] - varse[edges[e1]]
            if edges[e1] in coeff:
                left -= coeff[edges[e1]] * varsb[edges[e1]] * varsb[edges[e1]] * varsb[edges[e1]]
                left += relax[edges[e1]]
            if edges[e1] in consumption:
                right += consumption[edges[e1]]
        if e == 5:
            e1 = 13
            left += varsb[edges[e1]] - varse[edges[e1]]
            if edges[e1] in coeff:
                left -= coeff[edges[e1]] * varsb[edges[e1]] * varsb[edges[e1]] * varsb[edges[e1]]
                left += relax[edges[e1]]
            if edges[e1] in consumption:
                right += consumption[edges[e1]]
        if not debug:
            cons.append(mdl.add_general_constraint(left, z[edges[e]],  f"bal_e{n}"))
        else:
            cons.append(left - right)

    return np.array(cons)

constraints(varsbn, varsen, disbpn, disbmn)

slacks = constraints(varsb_sol, varse_sol, disbp_sol, disbm_sol, debug=True)
print("constraint_x0", slacks[:len(nodes)], slacks[len(nodes):])

def constraints_eq(varsb, varse, disbp, disbm, prodp, debug=False):
    cons = []

    sn = 0
    left = 0
    for e in range(len(edges)):
        if edges[e] in coeff:
            sn -= coeff[edges[e]] * varsb[edges[e]] * varsb[edges[e]] * varsb[edges[e]]
    #F = sn + 1.12 - prodpn[0]
    if not debug:
        cons.append(mdl.add_general_constraint(sn - prodp[0], var_sn, f"sn_e{n}"))
    else:
        cons.append(sn + 1.12 - prodp[0])
    # revers
    left = 0
    e = 9
    #F1 = varsb[e] - 29.3 #- x[2*len(edges)+10] # add disbal if it wxists
    left += varsb[edges[e]]

    if not debug:
        cons.append(mdl.add_general_constraint(left, fl_rest1, f"flow_rest{e}"))
    else:
        cons.append(varsb[edges[e]] - 29.3)
    left = 0
    e = 8
    #F1 = varsb[e] - 0.95 #- x[2*len(edges)+9]
    left += varsb[edges[e]]
    if not debug:
        cons.append(mdl.add_general_constraint(left, fl_rest2, f"flow_rest{e}"))
    else:
        cons.append(varsb[edges[e]] - 0.95)
    left = 0
    e = 2
    #F1 = varsb[edges[13]] - varse[edges[2]]+varsb[edges[6]]

    if not debug:
        cons.append(mdl.add_general_constraint(varsb[edges[13]] - varse[edges[2]]+varsb[edges[6]], fl_rest3, f"flow_rest{e}"))
    else:
        cons.append(varsb[edges[13]] - varse[edges[2]]+varsb[edges[6]])

    return np.array(cons)

constraints_eq(varsbn, varsen, disbpn, disbmn, prodpn, debug=False)

print("constraint_eq_x0", constraints_eq(varsb_sol, varse_sol, disbp_sol, disbm_sol, prodp_sol, debug=True))

mdl.write_mps("Ekater.mps")

mdl.add_start_mip_values(x0)
# result = mdl.solve_remote(name_mapping_file="Ekattest.map")
result = mdl.solve()
# # print("x =", result.get_variable_value(x))
# # print("y =", result.get_variable_value(y))
# print("Значение критерия =", result.get_objective_value())