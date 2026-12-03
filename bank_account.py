
import gradio as gr


# ================= BANK ACCOUNT CLASS =================

class BankAccount:

    email_count = 0

    def __init__(self, name, email, balance):
        self.name = name
        self.email = email
        self._balance = balance

        BankAccount.email_count += 1

    def deposit(self, amount):

        if amount <= 0:
            return "Enter a valid amount!"

        self._balance += amount
        return f"${amount} added successfully!"

    def withdraw(self, amount):

        if amount <= 0:
            return "Amount must be greater than 0"

        elif amount > self._balance:
            return "Insufficient balance!"

        else:
            self._balance -= amount
            return f"${amount} withdrawn successfully!"

    def displayAccount(self):

        return (
            f"Name: {self.name}\n"
            f"Email: {self.email}\n"
            f"Balance: ${self._balance}"
        )

    @property
    def balance(self):
        return self._balance


# ================= ACCOUNTS LIST =================

accounts = []


# ================= CREATE ACCOUNT =================

def create_account(name, email, balance):

    if not name or not email:
        return "Please enter name and email!"

    try:
        balance = float(balance)

        if balance < 0:
            return "Initial balance cannot be negative!"

    except (ValueError, TypeError):
        return "Please enter a valid balance!"

    account = BankAccount(name, email, balance)

    accounts.append(account)

    return f"Account created successfully for {name}!"


# ================= SHOW ACCOUNTS =================

def show_accounts():

    if len(accounts) == 0:
        return "No accounts available!"

    result = ""

    for i, account in enumerate(accounts):

        result += (
            f"Account {i + 1}\n"
            f"{account.displayAccount()}\n"
            f"------------------------\n"
        )

    return result


# ================= GET ACCOUNT =================

def get_account(index):

    try:
        index = int(index)

        if index < 1 or index > len(accounts):
            return None

        return accounts[index - 1]

    except (ValueError, TypeError):
        return None


# ================= DEPOSIT =================

def deposit_money(index, amount):

    account = get_account(index)

    if account is None:
        return "Invalid account number!"

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        return "Enter a valid amount!"

    return account.deposit(amount)


# ================= WITHDRAW =================

def withdraw_money(index, amount):

    account = get_account(index)

    if account is None:
        return "Invalid account number!"

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        return "Enter a valid amount!"

    return account.withdraw(amount)


# ================= CHECK BALANCE =================

def check_balance(index):

    account = get_account(index)

    if account is None:
        return "Invalid account number!"

    return (
        f"Account Holder: {account.name}\n"
        f"Current Balance: ${account.balance}"
    )


# ================= GRADIO INTERFACE =================

with gr.Blocks(title="Bank Management System") as demo:

    gr.Markdown("# 🏦 Bank Management System")
    gr.Markdown("Welcome to our simple banking application!")

    with gr.Tab("Create Account"):

        gr.Markdown("### Create a New Bank Account")

        name = gr.Textbox(label="Full Name")
        email = gr.Textbox(label="Email")
        initial_balance = gr.Number(
            label="Initial Balance",
            precision=2
        )

        create_btn = gr.Button("Create Account")

        create_output = gr.Textbox(
            label="Result"
        )

        create_btn.click(
            fn=create_account,
            inputs=[name, email, initial_balance],
            outputs=create_output
        )

    with gr.Tab("Show Accounts"):

        gr.Markdown("### All Bank Accounts")

        show_btn = gr.Button("Show All Accounts")

        accounts_output = gr.Textbox(
            label="Accounts Information",
            lines=15
        )

        show_btn.click(
            fn=show_accounts,
            inputs=None,
            outputs=accounts_output
        )

    with gr.Tab("Deposit"):

        gr.Markdown("### Deposit Money")

        deposit_index = gr.Number(
            label="Account Number",
            precision=0
        )

        deposit_amount = gr.Number(
            label="Amount",
            precision=2
        )

        deposit_btn = gr.Button("Deposit")

        deposit_output = gr.Textbox(label="Result")

        deposit_btn.click(
            fn=deposit_money,
            inputs=[deposit_index, deposit_amount],
            outputs=deposit_output
        )

    with gr.Tab("Withdraw"):

        gr.Markdown("### Withdraw Money")

        withdraw_index = gr.Number(
            label="Account Number",
            precision=0
        )

        withdraw_amount = gr.Number(
            label="Amount",
            precision=2
        )

        withdraw_btn = gr.Button("Withdraw")

        withdraw_output = gr.Textbox(label="Result")

        withdraw_btn.click(
            fn=withdraw_money,
            inputs=[withdraw_index, withdraw_amount],
            outputs=withdraw_output
        )

    with gr.Tab("Check Balance"):

        gr.Markdown("### Check Account Balance")

        balance_index = gr.Number(
            label="Account Number",
            precision=0
        )

        balance_btn = gr.Button("Check Balance")

        balance_output = gr.Textbox(
            label="Balance Information"
        )

        balance_btn.click(
            fn=check_balance,
            inputs=balance_index,
            outputs=balance_output
        )


# ================= RUN APPLICATION =================

demo.launch()
