from database.connection import Database


class RentalDAO:
    def __init__(self):
        self.db = Database()


    def add_car(self, car):
        conn=self.db.get_connection()
        cur=conn.cursor()
        sql="insert into car(model, branch_id, rate_per_day) values(%s, 1, %s)"
        cur.execute(sql, (car.model, car.rate_per_day))
        conn.commit()
        conn.close()

    def get_all_cars(self):
        conn=self.db.get_connection()
        cur=conn.cursor()
        sql="select c.car_id, c.model, b.name, c.rate_per_day, c.status from car c join branch b on c.branch_id = b.branch_id"
        cur.execute(sql)
        rows=cur.fetchall()
        conn.close()
        return rows

    def get_car_by_id(self, car_id):
        conn=self.db.get_connection()
        cur=conn.cursor()
        sql="select car_id, model, rate_per_day, status from car where car_id=%s"
        cur.execute(sql, (car_id,))
        row=cur.fetchone()
        conn.close()
        return row

  
    def add_customer(self, customer):
        conn=self.db.get_connection()
        cur=conn.cursor()
        sql="insert into customer(name, phone) values(%s, %s)"
        cur.execute(sql, (customer.name, customer.phone))
        conn.commit()
        new_id=cur.lastrowid
        conn.close()
        return new_id

    def get_all_customers(self):
        conn=self.db.get_connection()
        cur=conn.cursor()
        sql="select customer_id, name, phone from customer"
        cur.execute(sql)
        rows=cur.fetchall()
        conn.close()
        return rows

    def get_customer_by_id(self, customer_id):
        conn=self.db.get_connection()
        cur=conn.cursor()
        sql="select customer_id from customer where customer_id=%s"
        cur.execute(sql, (customer_id,))
        row=cur.fetchone()
        conn.close()
        return row

    def get_customer_by_phone(self, phone):
        conn=self.db.get_connection()
        cur=conn.cursor()
        sql="select customer_id from customer where phone=%s"
        cur.execute(sql, (phone,))
        row=cur.fetchone()
        conn.close()
        return row

    def rent_car(self, customer_id, car_id, days, total, mode):
        conn=self.db.get_connection()
        cur=conn.cursor()
        sql1="update car set status='RENTED' where car_id=%s and status='AVAILABLE'"
        cur.execute(sql1,(car_id,))
        if cur.rowcount==0:
            conn.close()
            return 0
        else:
            sql2="insert into rental(customer_id, car_id, start_date, days, total, status) values(%s, %s, curdate(), %s, %s, 'RENTED')"
            cur.execute(sql2, (customer_id, car_id, days, total))
            rental_id=cur.lastrowid
            sql3 = "insert into payment(rental_id, amount, mode) values(%s, %s, %s)"
            cur.execute(sql3,(rental_id,total,mode))
            conn.commit()
            conn.close()
            return rental_id

    def get_rental_by_id(self, rental_id):
        conn=self.db.get_connection()
        cur=conn.cursor()
        sql="select rental_id, car_id, status from rental where rental_id=%s"
        cur.execute(sql, (rental_id,))
        row=cur.fetchone()
        conn.close()
        return row

    def return_car(self, rental_id, car_id):
        conn=self.db.get_connection()
        cur=conn.cursor()

        sql1="update rental set status='RETURNED' where rental_id=%s"
        cur.execute(sql1, (rental_id,))

        sql2="update car set status='AVAILABLE' where car_id=%s"
        cur.execute(sql2, (car_id,))

        conn.commit()
        conn.close()

    def get_all_rentals(self):
        conn=self.db.get_connection()
        cur=conn.cursor()
        sql=("select r.rental_id, c.name, car.model, r.start_date, r.days, r.total, r.status "
               "from rental r "
               "join customer c on r.customer_id = c.customer_id "
               "join car on r.car_id = car.car_id")
        cur.execute(sql)
        rows=cur.fetchall()
        conn.close()
        return rows
