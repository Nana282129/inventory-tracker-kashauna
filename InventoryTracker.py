class InventoryTracker:
    def __init__(self):
        self.inventory = {}

        def checkStockLevel(self, item):
        if item in self.inventory:
            return self.inventory[item]
        return "Item not found"
    
    def alertLowStock(self, item, threshold=5):
        if item in self.inventory and self.inventory[item] < threshold:
            return f"Alert: {item} is low on stock"
        return f"{item} stock level is sufficient"