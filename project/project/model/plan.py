class Plan:
    def __init__(self, name, duration_days, price, plan_id=None):
        self.plan_id = plan_id
        self.name = name
        self.duration_days = duration_days
        self.price = price

    def __str__(self):
        return f"{self.plan_id}. {self.name} - {self.duration_days} days - Rs.{self.price}"