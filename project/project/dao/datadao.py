from database.connection import Database
from model.member import Member
from model.plan import Plan
from model.membership import Membership

class GymDAO:
    def __init__(self):
        self.db = Database()

    def create_table(self):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql1 = "create table if not exists members(mid int primary key auto_increment, name varchar(50), phone varchar(10) unique)"
        cur.execute(sql1)
        sql2 = "create table if not exists plans(plan_id int primary key auto_increment, name varchar(20) unique, duration_days int, price int)"
        cur.execute(sql2)
        sql3 = "create table if not exists memberships(msid int primary key auto_increment, mid int, plan_id int, start_date date, end_date date, foreign key(mid) references members(mid), foreign key(plan_id) references plans(plan_id))"
        cur.execute(sql3)
        sql4 = "create table if not exists payments(pid int primary key auto_increment, msid int, amount int, mode varchar(10), paid_on datetime default current_timestamp, foreign key(msid) references memberships(msid))"
        cur.execute(sql4)
        sql5 = "insert ignore into plans(name, duration_days, price) values('Monthly',30,1000),('Quarterly',90,2500),('Yearly',365,8000)"
        cur.execute(sql5)
        conn.commit()
        conn.close()

    def add_member(self, member):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = "insert into members(name, phone) values(%s, %s)"
        val = (member.name, member.phone)
        cur.execute(sql, val)
        conn.commit()
        new_id = cur.lastrowid
        conn.close()
        return new_id

    def get_all_members(self):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = "select mid, name, phone from members"
        cur.execute(sql)
        rows = cur.fetchall()
        conn.close()
        members = []
        for r in rows:
            members.append(Member(r[1], r[2], mid=r[0]))
        return members

    def get_by_phone(self, phone):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = "select mid, name, phone from members where phone=%s"
        cur.execute(sql, (phone,))
        r = cur.fetchone()
        conn.close()
        if r is None:
            return None
        return Member(r[1], r[2], mid=r[0])

    def search(self, keyword):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = "select mid, name, phone from members where name like %s or phone like %s"
        like = "%" + keyword + "%"
        cur.execute(sql, (like, like))
        rows = cur.fetchall()
        conn.close()
        members = []
        for r in rows:
            members.append(Member(r[1], r[2], mid=r[0]))
        return members

    def get_all_plans(self):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = "select plan_id, name, duration_days, price from plans"
        cur.execute(sql)
        rows = cur.fetchall()
        conn.close()
        plans = []
        for r in rows:
            plans.append(Plan(r[1], r[2], r[3], plan_id=r[0]))
        return plans

    def get_plan_by_id(self, plan_id):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = "select plan_id, name, duration_days, price from plans where plan_id=%s"
        cur.execute(sql, (plan_id,))
        r = cur.fetchone()
        conn.close()
        if r is None:
            return None
        return Plan(r[1], r[2], r[3], plan_id=r[0])
    def get_member_by_id(self, mid):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = "select mid, name, phone from members where mid=%s"
        cur.execute(sql, (mid,))
        r = cur.fetchone()
        conn.close()
        if r is None:
            return None
        return Member(r[1], r[2], mid=r[0])

    def get_last_end(self, mid):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = "select max(end_date) from memberships where mid=%s"
        cur.execute(sql, (mid,))
        last_end = cur.fetchone()[0]
        conn.close()
        return last_end

    def add_membership(self, membership, amount, mode):
        conn = self.db.get_connection()
        cur = conn.cursor()
        try:
            sql1 = "insert into memberships(mid, plan_id, start_date, end_date) values(%s, %s, %s, %s)"
            cur.execute(sql1, (membership.mid, membership.plan_id, membership.start_date, membership.end_date))
            msid = cur.lastrowid
            sql2 = "insert into payments(msid, amount, mode) values(%s, %s, %s)"
            cur.execute(sql2, (msid, amount, mode))
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()
    def get_history(self, mid):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = ("select p.name, pay.amount, pay.mode, ms.start_date, ms.end_date "
               "from memberships ms "
               "join plans p on ms.plan_id = p.plan_id "
               "join payments pay on pay.msid = ms.msid "
               "where ms.mid=%s order by ms.msid desc")
        cur.execute(sql, (mid,))
        rows = cur.fetchall()
        conn.close()
        return rows

    def get_expiring(self, days):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = ("select m.mid, m.name, m.phone, max(ms.end_date) as last_end "
               "from members m join memberships ms on m.mid = ms.mid "
               "group by m.mid, m.name, m.phone "
               "having last_end between curdate() and date_add(curdate(), interval %s day) "
               "order by last_end")
        cur.execute(sql, (days,))
        rows = cur.fetchall()
        conn.close()
        return rows

    def get_today_collection(self):
        conn = self.db.get_connection()
        cur = conn.cursor()
        sql = "select coalesce(sum(amount), 0) from payments where date(paid_on) = curdate()"
        cur.execute(sql)
        total = cur.fetchone()[0]
        conn.close()
        return int(total)