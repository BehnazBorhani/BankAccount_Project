class BankAccount:

    # فاز اول: سازنده کلاس
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self._history = []
        self.balance = balance

    # Getter موجودی
    @property
    def balance(self):
        return self._balance

    # Setter موجودی
    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value

    # فاز اول و دوم: واریز وجه و ثبت در تاریخچه
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    # نام جایگزین برای سازگاری با املای جزوه
    def deposite(self, amount):
        self.deposit(amount)

    # برداشت وجه
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    # ویژگی فقط خواندنی تاریخچه تراکنش‌ها
    @property
    def history(self):
        return self._history.copy()

    # فاز دوم: تعداد تراکنش‌ها
    def __len__(self):
        return len(self._history)

    # دسترسی به تراکنش‌ها با ایندکس
    def __getitem__(self, index):
        return self._history[index]

    # فاز سوم: نمایش خوانای حساب
    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    # نمایش فنی شیء
    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    # مقایسه برابری دو حساب بر اساس موجودی
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    # مقایسه کوچک‌تر بودن موجودی
    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    # جمع دو حساب بانکی
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = self.owner + " & " + other.owner
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    # افزایش موجودی با عملگر +=
    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # فاز چهارم: غیرفعال کردن حساب
    def close_account(self):
        self.is_active = False

    # تبدیل موجودی به float
    def __float__(self):
        return float(self.balance)

    # بررسی وضعیت منطقی حساب
    def __bool__(self):
        return self.is_active and self.balance > 0


# تابع اصلی برای آزمایش پروژه
def main():

    print("===== ساخت حساب اول =====")

    account = BankAccount("Ali", 5000)

    print(account)
    print("نمایش فنی حساب:", repr(account))

    # آزمایش واریز
    print("\n===== آزمایش واریز =====")

    try:
        account.deposit(2000)
        print("واریز با موفقیت انجام شد.")
        print("موجودی:", account.balance)

    except ValueError as error:
        print("خطا:", error)

    # آزمایش برداشت
    print("\n===== آزمایش برداشت =====")

    try:
        account.withdraw(1000)
        print("برداشت با موفقیت انجام شد.")
        print("موجودی:", account.balance)

    except ValueError as error:
        print("خطا:", error)

    # نمایش تاریخچه
    print("\n===== تاریخچه تراکنش‌ها =====")

    print(account.history)

    # نمایش تعداد تراکنش‌ها
    print("تعداد تراکنش‌ها:", len(account))

    # دسترسی به تراکنش اول
    print("اولین تراکنش:", account[0])

    # آزمایش موجودی منفی
    print("\n===== آزمایش موجودی منفی =====")

    try:
        account.balance = -500

    except ValueError as error:
        print("خطای مورد انتظار:", error)

    # ساخت حساب دوم
    print("\n===== ساخت حساب دوم =====")

    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    # آزمایش مقایسه حساب‌ها
    print("\n===== آزمایش مقایسه =====")

    print("آیا موجودی دو حساب برابر است؟", account == acc2)
    print("آیا موجودی حساب اول بیشتر است؟", account > acc2)

    # آزمایش جمع دو حساب
    print("\n===== آزمایش جمع حساب‌ها =====")

    acc3 = account + acc2

    print("حساب جدید:", acc3)
    print("موجودی حساب جدید:", acc3.balance)

    # آزمایش عملگر +=
    print("\n===== آزمایش عملگر += =====")

    account += 1000

    print("موجودی بعد از افزایش:", account.balance)
    print("تاریخچه جدید:", account.history)

    # غیرفعال کردن حساب
    print("\n===== غیرفعال کردن حساب =====")

    account.close_account()

    print("وضعیت حساب:", account.is_active)

    # تلاش برای واریز به حساب غیرفعال
    try:
        account.deposit(500)

    except ValueError as error:
        print("خطای مورد انتظار:", error)

    # تبدیل موجودی به float
    print("\n===== تبدیل نوع =====")

    print("موجودی به صورت float:", float(account))

    # بررسی وضعیت منطقی حساب
    print("\n===== بررسی وضعیت منطقی =====")

    if account:
        print("حساب فعال است و موجودی دارد.")

    else:
        print("حساب غیرفعال است یا موجودی ندارد.")

    print("\n===== پایان اجرای برنامه =====")


# اجرای تابع اصلی
if __name__ == "__main__":
    main()