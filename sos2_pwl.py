"""SOS2 for piecewise-linear approximation: y = f(x) through (0,0),(1,3),(2,1),(3,4); x fixed at 1.5, maximize y.
True f(1.5) = 2 (between (1,3) and (2,1)). Without SOS2 the LP mixes non-adjacent points: 0.75*(1,3)+0.25*(3,4) -> y=3.25."""
import arhiplexpy as ap

XS = [0.0, 1.0, 2.0, 3.0]
YS = [0.0, 3.0, 1.0, 4.0]


def run(mode):
    m = ap.Model()
    m.set_int_param("threads", 1)
    m.set_int_param("multiprocess_max_process_count", 1)
    lam = [m.add_variable(0, 1, var_name=f"lam{i}") for i in range(len(XS))]
    x = m.add_variable(0, 3, var_name="x")
    y = m.add_variable(-10, 10, var_name="y")
    m.add_constraint(x == sum(XS[i] * lam[i] for i in range(4)), "x_def")
    m.add_constraint(y == sum(YS[i] * lam[i] for i in range(4)), "y_def")
    m.add_constraint(sum(lam) == 1, "convex")
    m.add_constraint(x == 1.5, "x_fix")
    if mode == "default_weights":
        m.add_sos(2, lam, name="pwl")
    elif mode == "weights_xs":
        m.add_sos(2, lam, XS, "pwl")
    m.set_objective(y, ap.objective_sense.maximize)
    r = m.solve()
    print(f"{mode:16} status={r.get_solution_status()} y={r.get_variable_value(y):.4f} "
          f"lambda={[round(r.get_variable_value(v), 4) for v in lam]}")


for mode in ("no_sos", "default_weights", "weights_xs"):
    run(mode)
