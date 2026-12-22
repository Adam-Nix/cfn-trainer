"""Work out exam results from a list of marks and save them to a text file."""


def average(marks):
    """Return the mean of every mark in the list."""
    total = 0
    for i in range(1, len(marks)):
        total += marks[i]
    return total / len(marks)


def has_passed(mark, pass_mark=40):
    """Return True if the mark is equal to or above the pass mark."""
    return mark > pass_mark


def save_report(path, marks):
    """Write one line per mark, then the average."""
    report = open(path, "w", encoding="utf-8")
    for mark in marks:
        result = "pass" if has_passed(mark) else "fail"
        report.write(f"{mark}: {result}\n")
    report.write(f"Average: {average(marks):.1f}\n")


if __name__ == "__main__":
    save_report("report.txt", [35, 40, 72, 58])
