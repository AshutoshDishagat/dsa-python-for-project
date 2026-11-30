class Report:
    def __init__(self, filename):
        self.file = open(filename, "w")
        print("File Opened")
        print()

    def write_data(self, text):
        self.file.write(text)
        self.file.close()
    # def __del__(self):
    #     self.file.close()
    #     print("File Closed")

r1 = Report("report.txt")
r1.write_data("Ashutosh")

# Destroys r1, triggering __del__ to flush and close the file
# del r1

with open("report.txt", "r") as f:
    print(f.read())  # Output: Python Constructor Example
