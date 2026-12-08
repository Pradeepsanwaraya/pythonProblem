from datetime import date, timedelta
from dao.datadao import GymDAO
from model.membership import Membership


class GymService:
    MODES = {1: "CASH", 2: "UPI", 3: "CARD"}

    def __init__(self):
        self.dao = GymDAO()
        self.dao.create_table()

    def _is_valid(self, member):
        if not member.name.strip():
            return "Name khali nahi ho sakta"
        if not member.phone.isdigit() or len(member.phone) != 10:
            return "Phone number 10 digit ka hona chahiye"
        return None

    def add_member(self, member):
        error = self._is_valid(member)
        if error:
            return error
        if self.dao.get_by_phone(member.phone):
            return "Ye phone number pehle se registered hai"
        new_id = self.dao.add_member(member)
        return f"member added, ID = {new_id}"

    def get_all_members(self):
        return self.dao.get_all_members()

    def search_members(self, keyword):
        return self.dao.search(keyword)

    def get_all_plans(self):
        return self.dao.get_all_plans()

    def buy_plan(self, mid, plan_id, mode_no):
        if self.dao.get_member_by_id(mid) is None:
            return "member nahi mila"
        plan = self.dao.get_plan_by_id(plan_id)
        if plan is None:
            return "galat plan"
        if mode_no not in self.MODES:
            return "galat payment mode"

        # plan abhi active hai toh nayi plan uske agle din se shuru hogi
        last_end = self.dao.get_last_end(mid)
        today = date.today()
        if last_end is not None and last_end >= today:
            start = last_end + timedelta(days=1)
        else:
            start = today
        end = start + timedelta(days=plan.duration_days - 1)

        membership = Membership(mid, plan.plan_id, start, end)
        self.dao.add_membership(membership, plan.price, self.MODES[mode_no])
        return f"Rs.{plan.price} received. {plan.name} plan: {start} se {end} tak"
    def get_status(self, mid):
        member = self.dao.get_member_by_id(mid)
        if member is None:
            return None
        history = self.dao.get_history(mid)
        if not history:
            state = "abhi koi membership nahi hai"
        else:
            last_end = max(h[4] for h in history)
            if last_end >= date.today():
                days_left = (last_end - date.today()).days
                state = f"ACTIVE, {days_left} din baaki"
            else:
                state = f"EXPIRED on {last_end}"
        return member, state, history

    def get_expiring(self):
        return self.dao.get_expiring(7)

    def get_today_collection(self):
        return self.dao.get_today_collection()