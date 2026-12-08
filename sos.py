class Complaint:
    def __init__(self, id, title, desc, cat, status="Pending"):
        self.id, self.title, self.desc, self.cat, self.status = int(id), title, desc, cat, status
    def __str__(self):
        return f"[{self.id}] {self.title} | {self.cat} | {self.status} | {self.desc}"
class FileHandler:
    FILE = "complaints.txt"
    @staticmethod
    def load():
        try:
            return [Complaint(*l.strip().split("|")) for l in open(FileHandler.FILE) if l.strip()]
        except FileNotFoundError:
            return []
    @staticmethod
    def save(lst):
        with open(FileHandler.FILE, "w") as f:
            for c in lst:
                f.write(f"{c.id}|{c.title}|{c.desc}|{c.cat}|{c.status}\n")
class ComplaintManager:
    STATUS = {"1": "Pending", "2": "In Progress", "3": "Resolved"}
    def __init__(self):
        self.lst = FileHandler.load()
    def view(self):
        print("\n".join(map(str, self.lst)) or "No complaints.")
    def update(self, id, s):
        for c in self.lst:
            if c.id == id and s in self.STATUS:
                c.status = self.STATUS[s]
                return FileHandler.save(self.lst)
        print("Invalid ID or status.")
    def delete(self, id):
        self.lst = [c for c in self.lst if c.id != id]
        FileHandler.save(self.lst)
m = ComplaintManager()
while (ch := input("\n1.View 2.Update 3.Delete 0.Exit > ")) != "0":
    try:
        if ch == "1": m.view()
        elif ch == "2": m.update(int(input("ID: ")), input("1.Pending 2.In Progress 3.Resolved: "))
        elif ch == "3": m.delete(int(input("ID: ")))
    except ValueError:
        print("Enter a valid number.")