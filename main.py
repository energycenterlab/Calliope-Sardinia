import calliope

calliope.set_log_verbosity('INFO', include_solver_output=True)

model = calliope.read_yaml("model.yaml")
model.build()
model.solve()