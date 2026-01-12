class Customer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

class Device:
    def __init__(self, model, issue, technician, status="Pending"):
        self.model = model
        self.issue = issue
        self.technician = technician
        self.status = status
