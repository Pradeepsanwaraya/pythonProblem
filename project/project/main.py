from service.gymservice import GymService
from model.member import Member


class GymApp:
    def __init__(self):
        self.service = GymService()

    def show_menu(self):
        print()
        print("1. add member")
        print("2. show all members")
        print("3. search member (name/phone)")
        print("4. view plans")
        print("5. buy / renew plan")
        print("6. member status")
        print("7. expiring in 7 days")
        print("8. today's collection")
        print("9. exit")

    def run(self):
        while True:
            self.show_menu()
            try:
                choice = int(input("enter your choice: "))

                if choice == 1:
                    name = input("enter name: ")
                    phone = input("enter phone (10 digit): ").strip()
                    member = Member(name, phone)
                    print(self.service.add_member(member))

                elif choice == 2:
                    members = self.service.get_all_members()
                    if not members:
                        print("koi member nahi hai")
                    for m in members:
                        print(m)

                elif choice == 3:
                    keyword = input("enter name or phone: ").strip()
                    members = self.service.search_members(keyword)
                    if not members:
                        print("member nahi mila")
                    for m in members:
                        print(m)

                elif choice == 4:
                    for p in self.service.get_all_plans():
                        print(p)

                elif choice == 5:
                    mid = int(input("enter member id: "))
                    for p in self.service.get_all_plans():
                        print(p)
                    plan_id = int(input("choose plan id: "))
                    print("1. CASH  2. UPI  3. CARD")
                    mode_no = int(input("payment mode: "))
                    print(self.service.buy_plan(mid, plan_id, mode_no))

                elif choice == 6:
                    mid = int(input("enter member id: "))
                    result = self.service.get_status(mid)
                    if result is None:
                        print("member nahi mila")
                    else:
                        member, state, history = result
                        print(member)
                        print("Status:", state)
                        for h in history:
                            print(f"  {h[0]:<10} Rs.{h[1]:<6} {h[2]:<5} {h[3]} -> {h[4]}")

                elif choice == 7:
                    rows = self.service.get_expiring()
                    if not rows:
                        print("agle 7 din mein koi plan expire nahi ho raha")
                    for r in rows:
                        print(f"ID={r[0]}, Name={r[1]}, Phone={r[2]}, End date={r[3]}")

                elif choice == 8:
                    print("aaj ka collection: Rs.", self.service.get_today_collection())

                elif choice == 9:
                    print("Bye!")
                    break

                else:
                    print("galat choice")
            except ValueError:
                print("number sahi daalo")
            except Exception as e:
                print("Database error:", e)


if __name__ == "__main__":
    app = GymApp()
    app.run()