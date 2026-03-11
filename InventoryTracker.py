class InventoryTracker:
    def __init__(self):
        self.inventory = {}

        def checkStockLevel(self, item):
        if item in self.inventory:
            return self.inventory[item]
        return "Item not found"