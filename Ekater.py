
import time

import arhiplexpy as ap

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
result = mdl.solve_remote(name_mapping_file="ekater.map")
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

prodp = {}
for i in range(1):
    v = mdl.add_variable(0, 1e6, var_name=f"prod{i}")
    prodp[i] = v

def objective(x, disbp, disbm, prodp):
    goal_cube = 0
    for e in edges:
        if e in coeff:
            goal_cube += coeff[e] * x[e] * x[e] * x[e]
    for n in nodes:
        goal_cube += 1e-5 * (disbp[n] + disbm[n])
    goal_cube += 1e-3 * prodp[0]
    return goal_cube


def sn(x):
    goal_cube = 0
    for e in edges:
        if e in coeff:
            goal_cube += coeff[e] * x[e] * x[e] * x[e]
    return goal_cube

goal = mdl.add_variable(0, 1e4, var_name="goal")

goal_cube = objective(varsb, disbp, disbm, prodp)
stn = sn(varsb)

mdl.add_general_constraint(goal_cube, goal, "criterion")
mdl.set_objective(goal, ap.objective_sense.minimize)

varsb_sol = x0[:len(len(varsb))]

goal_x0 = objective(varsb_sol)
print('goal(x0)', goal_x0)

sn_0 = sn(varsb_sol)
print('sn(x0)', sn_0)
