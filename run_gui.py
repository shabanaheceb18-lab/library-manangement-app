import tkinter as tk

from view.dashboard import Dashboard
from model.book import ManageBook
from model.student import ManageStudent
from model.issue import IssueManager
from view.issues_management import IssueManagementApp


root = tk.Tk()

app = Dashboard(
    root
)

bookDB = ManageBook()

studentDB = ManageStudent()

issueDB = IssueManager(
    bookDB,
    studentDB
)
root.mainloop()
IssueManagementApp(
    root,
    issueDB,
    bookDB,
    studentDB
)

