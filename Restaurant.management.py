import tkinter as tk
from tkinter import ttk, messagebox
class RestaurantManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management System")
        self.setup_background(root)
        self.menu_item = { 
            "PIZZA" : 3,
            "FRIES" : 2,
            "BURGER" : 5,
            "PASTA" : 4,
            "DRINKS" : 1,
            "NOODLES" : 3}
        self.exchange_rate = 82
        frame = ttk.Frame(root)
        frame.place(relx = 0.5, rely = 0.5, anchor = tk.CENTER)
        ttk.Label(frame, text="Restaurant Management System", font=("Helvetica", 16)).grid(row=0, column=0, columnspan=2, pady=10)
        self.menu_label = {}
        self.menu_quantity = {}
        for i, (item, price) in enumerate(self.menu_item.items()):
            self.menu_label[item] = ttk.Label(frame, text=f"{item}: ${price}", font=("Helvetica", 12))
            self.menu_label[item].grid(row=i+1, column=0, sticky=tk.W, padx=10, pady=5)
            self.menu_quantity[item] = tk.IntVar()
            ttk.Entry(frame, textvariable=self.menu_quantity[item]).grid(row=i+1, column=1, padx=10, pady=5)
        self.currency_var = tk.StringVar()
        ttk.Label ( frame, text="Select Currency:", font=("Helvetica", 12)).grid(row=len(self.menu_item)+1, column=0, sticky=tk.W, padx=10, pady=5)
        currency_dropdown = ttk.Combobox(frame, textvariable=self.currency_var, values=["USD", "INR"], state="readonly")
        currency_dropdown.grid(row=len(self.menu_item)+1, column=1, padx=10, pady=5)
        currency_dropdown.current(0)
        self.currency_var.trace_add("write", self.update_menu_prices)
        order_button = ttk.Button(frame, text ="Place Order",command=self.place_order)
        order_button.grid(row=len(self.menu_item)+2, column=0, columnspan=2, pady=10)
    def update_menu_prices(self , *args):
            currency = self.currency_var.get()
            symbol = "₹" if currency == "INR" else "$"
            rate = self.exchange_rate if currency == "INR" else 1
            for item, label in self.menu_label.items():
                price = self.menu_item[item] * rate
                label.config(text=f"{item} {symbol}{price}")
    def place_order(self):
            total_cost = 0
            order_summary = "Order Summary:\n"
            currency = self.currency_var.get()
            symbol = "₹" if currency == "INR" else "$"
            rate = self.exchange_rate if currency == "INR" else 1

            for item, entry in self.menu_quantity.items():
                quantity= entry.get()
                if quantity > 0:
                    price = self.menu_item[item] * rate
                    cost = price * quantity
                    total_cost += cost
                    order_summary += f"{item}: {quantity} x {symbol}{price} = {symbol}{cost}\n"
            if total_cost > 0 :
                order_summary += f"\nTotal Cost: {symbol}{total_cost}"
                messagebox.showinfo("Order Placed",order_summary)
            else:
                messagebox.showerror("ERROR!!..","Please order at least one item")

    def setup_background(self,root):
        bg_width, bg_height = 800, 600
        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack()
        original_image = tk.PhotoImage(file=r"C:\Users\user\Desktop\python course\lesson 39\item 2.png")
        background_image = original_image.subsample(original_image.width() // bg_width, original_image.height() // bg_height)
        canvas.create_image(0, 0, anchor=tk.NW, image=background_image)
        canvas.image = background_image
root = tk.Tk()
app= RestaurantManagementApp(root)
root.geometry("800x600")
root.mainloop()




