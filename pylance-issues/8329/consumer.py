from model import build
value = build()
label: str = value.render('v', 2)
weights: list[float] = value.weights(2.0)
member: str = value.name
count: int = value.count
probe = value
# churn
