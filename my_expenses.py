from tkinter import CENTER, Tk, messagebox,ttk 

# Initialize main window
root = Tk()
root.geometry("600x500")
root.title("Transaction Entry Form")

root.rowconfigure(index=0, weight=1)
root.rowconfigure(index=1, weight=1)
root.rowconfigure(index=2, weight=1)
app_title = ttk.Label(root, text="My Expenses Tracker", font=("Segoe UI", 16, "bold"), anchor="center")
app_title.grid(column=0, row=0, columnspan=2)
# Transaction data storage
transaction_list = []

# Form Frame
form_frame = ttk.LabelFrame(root, text="Add Transaction")
form_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
form_frame.columnconfigure(0, weight=1)
form_frame.columnconfigure(1, weight=2)

# Transaction Name
name_label = ttk.Label(form_frame, text="Transaction Name:")
name_label.grid(row=0, column=0, sticky="e", padx=5, pady=5)
name = ttk.Entry(form_frame)
name.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

# Transaction Details
details_label = ttk.Label(form_frame, text="Details:")
details_label.grid(row=1, column=0, sticky="e", padx=5, pady=5)
details = ttk.Entry(form_frame)
details.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

# Transaction Amount
amount_label = ttk.Label(form_frame, text="Amount:")
amount_label.grid(row=2, column=0, sticky="e", padx=5, pady=5)
amount = ttk.Entry(form_frame)
amount.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

# Category
category_label = ttk.Label(form_frame, text="Category:")
category_label.grid(row=3, column=0, sticky="e", padx=5, pady=5)
category = ttk.Combobox(form_frame, state="readonly", values=["Salary", "Bills", "Food", "Rent", "Fuel", "Other"])
category.grid(row=3, column=1, sticky="ew", padx=5, pady=5)

# Type
type_label = ttk.Label(form_frame, text="Type:")
type_label.grid(row=4, column=0, sticky="e", padx=5, pady=5)
type = ttk.Combobox(form_frame, state="readonly", values=["Income", "Expense"])
type.grid(row=4, column=1, sticky="ew", padx=5, pady=5)

# Table Frame
table_frame = ttk.LabelFrame(root, text="Transaction Table")
table_frame.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

# Treeview Table
transaction_table = ttk.Treeview(table_frame, columns=("c1", "c2", "c3", "c4", "c5"), show='headings')
transaction_table.heading("c1", text="Name")
transaction_table.heading("c2", text="Details")
transaction_table.heading("c3", text="Amount")
transaction_table.heading("c4", text="Category")
transaction_table.heading("c5", text="Type")

for col in ("c1", "c2", "c3", "c4", "c5"):
    transaction_table.column(col, anchor=CENTER)

transaction_table.grid(row=0, column=0, sticky="nsew")

# Refresh Table Function
def refresh_table():
    transaction_table.delete(*transaction_table.get_children())
    for txn in transaction_list:
        transaction_table.insert('', 'end', values=(txn["name"], txn["details"], txn["amount"], txn["category"], txn["type"]))

# Submit Button Function
def submit():
    t_name = name.get()
    t_details = details.get()
    t_amount = amount.get()
    t_category = category.get()
    t_type = type.get()

    if t_name and t_details and t_amount and t_category and t_type:
        try:
            t_amount = float(t_amount)
            transaction_list.append({
                "name": t_name,
                "details": t_details,
                "amount": t_amount,
                "category": t_category,
                "type": t_type
            })
            refresh_table()
            name.delete(0, 'end')
            details.delete(0, 'end')
            amount.delete(0, 'end')
            category.set('')
            type.set('')
            messagebox.showinfo("Success", "Transaction Added Successfully")
        except ValueError:
            messagebox.showerror("Error", message= "Amount must be a number")
            print("Amount must be a number")
    else:
        messagebox.showerror("Error", message= "Please fill all the details")
        print("Please fill all the details")

# Submit Button
submit_button = ttk.Button(form_frame, text="Submit", command=submit)
submit_button.grid(row=5, column=0, columnspan=2, pady=10)

# Run the app
root.mainloop()