class Membership:
    def __init__(self, mid, plan_id, start_date, end_date, msid=None):
        self.msid = msid
        self.mid = mid
        self.plan_id = plan_id
        self.start_date = start_date
        self.end_date = end_date