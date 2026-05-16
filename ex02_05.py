STANDARD_HOURS = 44
OVERTIME_RATE = 1.5


def calculate_weekly_salary(hours_worked, hourly_rate):
    if hours_worked <= STANDARD_HOURS:
        return hours_worked * hourly_rate
    overtime_hours = hours_worked - STANDARD_HOURS
    return (STANDARD_HOURS * hourly_rate) + (overtime_hours * hourly_rate * OVERTIME_RATE)


def main():
    hours_worked = float(input("Nhap so gio lam viec trong tuan: "))
    hourly_rate = float(input("Nhap luong theo gio: "))
    salary = calculate_weekly_salary(hours_worked, hourly_rate)
    print(f"Tien luong thuc nhan: {salary:.2f}")


if __name__ == "__main__":
    main()

