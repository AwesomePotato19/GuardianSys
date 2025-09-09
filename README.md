GuardianSys is a system to help facilitate data management in correctional facilities. It is built using Python and MySQL, aiming to simplify the handling of prisoner information and visitation scheduling processes, making them more efficient and secure. It offers an all-in-one complete solution to maintain prisoner records, track prisoner information, and schedule visitation appointments for family and friends.

SOFTWARE REQUIREMENTS:
  Python
  MySQL 8.0 or higher

Dependencies:
  mysql-connector-python library for database connectivity
  tkinter library for user interface

SETUP:
  A database called "prison" should be setup in MySQL. The password in the code is set to "password", so your MySQL password can be inserted at line 10.
  Two tables are required:
  1. "Prisoners" table with attributes (pno, pname, sex, dob, bdgp, crimoff, regdate, duration).

     Sample data: (P001, John Doe, M, 1989-03-20, B+, Theft, 2024-01-20, 1)
  3. "Appointment" table with attributes (ADate, pno, Vname, StartTime, EndTime)

     Sample data: (2024-05-12, P001, Emily Carter, 1030, 1045)
