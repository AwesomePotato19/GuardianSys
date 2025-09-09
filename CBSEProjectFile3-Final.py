#importing the modules
import tkinter as tk
from tkinter import PhotoImage
from tkinter import ttk
from tkinter import *
import mysql.connector


#setting up mysql connection
con=mysql.connector.connect(host='localhost',user='root',password='password',database='prison')
cur=con.cursor()

color1 = "#000"
color2 = "#f980ff"
color3 = "#AAA"
color4 = "#888"


#----- Home Page Code -----
def createhomepage():
    #Page Mobility Functions
    def homepagetoprisoners():
        homepage.destroy()
        addprisonerdata()
    def homepagetoapts():
        homepage.destroy()
        addappointmentdata()
    def homepagetoview():
        homepage.destroy()
        viewplus()
    def homepagetoremove():
        homepage.destroy()
        freeprisoner()
       
    homepage = tk.Tk()
    homepage.title("GuardianSys")
    homepage.geometry("720x720")
    
    bg = PhotoImage(file='bg1.png')
    bglabel = tk.Label(homepage, image = bg) 
    bglabel.place(x = 0, y = 0)
    
    heading = tk.Label(homepage, text="GuardianSys", font=('Impact',80), fg=color1, bg=color2)
    heading.pack(padx=20, pady=60)
    

    button1 = tk.Button(homepage, text="Add Prisoner Data", font=('Courier',18), command=homepagetoprisoners)
    button1.pack(padx=30, pady=20)

    button2 = tk.Button(homepage, text="Remove Prisoner Data", font=('Courier',18), command=homepagetoremove)
    button2.pack(padx=30, pady=20)

    button3 = tk.Button(homepage, text="Set Appointment", font=('Courier',18), command=homepagetoapts)
    button3.pack(padx=30, pady=20)
    
    button4 = tk.Button(homepage, text="View Database", font=('Courier',18), command=homepagetoview)
    button4.pack(padx=30, pady=20)
    
    homepage.mainloop()
    
    
    
#----- Add Prisoner Page Code -----


def addprisonerdata():
    #Page Mobility Functions
    def add1tohomepage():
        window1.destroy()
        createhomepage()
    def add1tosubmit():
        
        PNO=entry1.get()
        PNAME=entry2.get()
        SEX=dropbox3.get()
        DOB=entry4.get()
        BDGP=dropbox5.get()
        CO=entry6.get()
        REGDATE=entry7.get()
        DUR=entry8.get()
        
        st="insert into prisoners values('{}','{}','{}','{}','{}','{}','{}',{})".format(PNO,PNAME,SEX,DOB,BDGP,CO,REGDATE,DUR)
        cur.execute(st)
        con.commit()
        
        window1.destroy()        
        submitdata()
    
    window1 = tk.Tk()
    window1.title("GuardianSys/AddPrisonerData")
    window1.geometry("1280x720")
    
    bg = PhotoImage(file='bg2.jpg')
    bglabel = tk.Label(window1, image = bg) 
    bglabel.place(x = 0, y = 0)
    
    heading = tk.Label(window1, text="Add Prisoner Data", font=('Impact',80), fg=color1, bg=color2)
 
    heading.pack(padx=20, pady=50)
    
    text1 = tk.Label(window1, text= "Prisoner Number", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text1.place(x=130,y=270)

    entry1 = tk.Entry(window1, width=50, font=('Courier',14), bg=color3)
    entry1.place(x=125+250,y=270,height=28,width=300)
    
    text2 = tk.Label(window1, text= "Prisoner Name", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text2.place(x=130,y=270+35)

    entry2 = tk.Entry(window1, width=50, font=('Courier',14), bg=color3)
    entry2.place(x=125+250,y=270+35,height=28,width=300)
    
    text3 = tk.Label(window1, text= "Sex", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text3.place(x=130,y=270+35+35)
    
    dropbox3 = ttk.Combobox(window1, values=["M","F"])
    dropbox3.place(x=125+250,y=270+35+35,height=28,width=300)
    
    text4 = tk.Label(window1, text= "Date Of Birth", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text4.place(x=130,y=270+35+35+35)

    entry4 = tk.Entry(window1, width=50, font=('Courier',14), bg=color3)
    entry4.place(x=125+250,y=270+35+35+35,height=28,width=300)
    
    label5 = tk.Label(window1, text= "(Format: YYYY-MM-DD)", anchor="w", width=20,font=('Courier',11), bg=color3)  
    label5.place(x=125+250+315,y=270+35+35+35+2)
    
    text5 = tk.Label(window1, text= "Blood Group", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text5.place(x=130,y=270+35+35+35+35)
    
    dropbox5 = ttk.Combobox(window1, values=["A+","A-","B+","B-","AB+","AB-","O+","O-"])
    dropbox5.place(x=125+250,y=270+35+35+35+35,height=28,width=300)
    
    text6 = tk.Label(window1, text= "Criminal Offense", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text6.place(x=130,y=270+35+35+35+35+35)

    entry6 = tk.Entry(window1, width=50, font=('Courier',14), bg=color3)
    entry6.place(x=125+250,y=270+35+35+35+35+35,height=28,width=300)
    
    text7 = tk.Label(window1, text= "Registration Date", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text7.place(x=130,y=270+35+35+35+35+35+35)

    entry7 = tk.Entry(window1, width=50, font=('Courier',14), bg=color3)
    entry7.place(x=125+250,y=270+35+35+35+35+35+35,height=28,width=300)
    
    label7 = tk.Label(window1, text= "(Format: YYYY-MM-DD)", anchor="w", width=20,font=('Courier',11), bg=color3)  
    label7.place(x=125+250+315,y=270+35+35+35+35+35+35+2)
    
    text8 = tk.Label(window1, text= "Duration", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text8.place(x=130,y=270+35+35+35+35+35+35+35)

    entry8 = tk.Entry(window1, width=50, font=('Courier',14), bg=color3)
    entry8.place(x=125+250,y=270+35+35+35+35+35+35+35,height=28,width=300)
    
    
    button1 = tk.Button(window1, text="Back", font=('Courier',18), command=add1tohomepage)
    button1.place(x=900,y=270+35+35+35+15)

    button2 = tk.Button(window1, text="Submit", font=('Courier',18), command=add1tosubmit)
    button2.place(x=900,y=270+35+35+35+35+35+15)
    
    window1.mainloop()



#----- Remove Prisoner Data -----
def freeprisoner():
    #Page Mobility Functions
    def deletetohomepage():
        window1.destroy()
        createhomepage()
    def deletetosubmit():

        PNO=entry1.get()
        
        st="delete from prisoners where pno = '{}'".format(PNO)
        cur.execute(st)
        con.commit()
        
        window1.destroy()        
        submitdata()
    
    window1 = tk.Tk()
    window1.title("GuardianSys/RemovePrisonerData")
    window1.geometry("1280x720")
    
    bg = PhotoImage(file='bg2.jpg')
    bglabel = tk.Label(window1, image = bg) 
    bglabel.place(x = 0, y = 0)
    
    heading = tk.Label(window1, text="Remove Prisoner Data", font=('Impact',80), fg=color1, bg=color2)
    heading.pack(padx=20, pady=50)
    
    text1 = tk.Label(window1, text= "Prisoner Number", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text1.place(x=130,y=270)

    entry1 = tk.Entry(window1, width=50, font=('Courier',14), bg=color3)
    entry1.place(x=125+250,y=270,height=28,width=300)
    
    button1 = tk.Button(window1, text="Back", font=('Courier',18), command=deletetohomepage)
    button1.place(x=900,y=270+35+35+35+15)

    button2 = tk.Button(window1, text="Delete", font=('Courier',18), command=deletetosubmit)
    button2.place(x=900,y=270+35+35+35+35+35+15)
    
    window1.mainloop()

#----- Appointment Page Code -----


def addappointmentdata():
    #Page Mobility Functions
    def aptstohomepage():
        window2.destroy()
        createhomepage()
    
    def submitapts():
        
        AD=entry1.get()
        PNO=entry2.get()
        VNAME=entry3.get()
        ST=entry4.get()
        ET=entry5.get()
        ST=int(ST)
        ET=int(ET)
        
        st="insert into appointments values('{}','{}','{}',{},{})".format(AD,PNO,VNAME,ST,ET)
        cur.execute(st)
        con.commit()
        
        window2.destroy()
        submitdata()
    
    window2 = tk.Tk()
    window2.title("GuardianSys/SetAppointment")
    window2.geometry("1280x720")

    bg = PhotoImage(file='bg2.jpg')
    bglabel = tk.Label(window2, image = bg) 
    bglabel.place(x = 0, y = 0)
    
    heading = tk.Label(window2, text="Set Appointment", font=('Impact',80), fg=color1, bg=color2)
    heading.pack(padx=20, pady=50)
    
    text1 = tk.Label(window2, text= "Appointment Date", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text1.place(x=130,y=270)

    entry1 = tk.Entry(window2, width=50, font=('Courier',14), bg=color3)
    entry1.place(x=125+250,y=270,height=28,width=300)
    
    label1 = tk.Label(window2, text= "(Format: YYYY-MM-DD)", anchor="w", width=20,font=('Courier',11), bg=color3)  
    label1.place(x=125+250+315,y=270+2)
    
    text2 = tk.Label(window2, text= "Prisoner Number", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text2.place(x=130,y=270+35)

    entry2 = tk.Entry(window2, width=50, font=('Courier',14), bg=color3)
    entry2.place(x=125+250,y=270+35,height=28,width=300)
    
    text3 = tk.Label(window2, text= "Visitor Name", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text3.place(x=130,y=270+35+35)

    entry3 = tk.Entry(window2, width=50, font=('Courier',14), bg=color3)
    entry3.place(x=125+250,y=270+35+35,height=28,width=300)
    
    text4 = tk.Label(window2, text= "Start Time", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text4.place(x=130,y=270+35+35+35)

    entry4 = tk.Entry(window2, width=50, font=('Courier',14), bg=color3)
    entry4.place(x=125+250,y=270+35+35+35,height=28,width=300)
    
    text5 = tk.Label(window2, text= "End Time", anchor="w", width=20,font=('Courier',14), bg=color3)  
    text5.place(x=130,y=270+35+35+35+35)

    entry5 = tk.Entry(window2, width=50, font=('Courier',14), bg=color3)
    entry5.place(x=125+250,y=270+35+35+35+35,height=28,width=300)
    
    button1 = tk.Button(window2, text="Back", font=('Courier',18), command=aptstohomepage)
    button1.place(x=900,y=270+35+35+35+15)

    button2 = tk.Button(window2, text="Submit", font=('Courier',18), command=submitapts)
    button2.place(x=900,y=270+35+35+35+35+35+15)
    
    window2.mainloop()



#----- Submit Page Code -----
def submitdata():
    #Page Mobility Functions
    def submittohomepage():
        submitwindow.destroy()
        createhomepage()
    submitwindow = tk.Tk()
    submitwindow.title("GuardianSys/SubmittedSuccesfully")
    submitwindow.geometry("1280x720")
    
    bg = PhotoImage(file='bg2.jpg')
    bglabel = tk.Label(submitwindow, image = bg) 
    bglabel.place(x = 0, y = 0)
    
    heading = tk.Label(submitwindow, text="Data Submitted Succesfully", font=('Impact',80), fg=color1, bg=color2)
 
    heading.pack(padx=20, pady=50)
    
    button1 = tk.Button(submitwindow, text="Back to Homepage", font=('Courier',18), command=submittohomepage)
    button1.pack(padx=20, pady=30)

    submitwindow.mainloop()



#----- View Page Code -----
def viewplus():
    #Page Mobility Functions
    def viewtohomepage():
        view.destroy()
        createhomepage()
    view = tk.Tk()
    view.title("GuardianSys/SetAppointment")
    view.geometry("1280x720")
    
    bg = PhotoImage(file='bg2.jpg')
    bglabel = tk.Label(view, image = bg) 
    bglabel.place(x = 0, y = 0)
    
    heading = tk.Label(view, text="Databases", font=('Impact',80), fg=color1, bg=color2)
    heading.pack(padx=20, pady=50)
    
    cur.execute("select * from prisoners")
    PT=cur.fetchall()
    cur.execute("select * from appointments")
    AS=cur.fetchall()
    
    global total_rows
    global total_columns
    
    total_rows=0
    total_columns = 0
    
    #Table Page 
    class Table:
        def __init__(self,root):
            for i in range(total_rows):
                for j in range(total_columns):    
                    self.e = Entry(root, width=15, fg='blue',
                                   font=('Arial',12,'bold'))
                    self.e.grid(row=i, column=j)
                    self.e.insert(END, lst[i][j])
    
    lst=PT
    total_rows = len(lst)
    total_columns = len(lst[0])
    root1 = tk.Tk()
    t = Table(root1)
    
    
    lst=AS
    total_rows = len(lst)
    total_columns = len(lst[0])
    root2 = tk.Tk()
    t = Table(root2)
    
    
    backbutton = tk.Button(view, text="Homepage", font=('Courier',18), command=viewtohomepage)
    backbutton.place(x=574, y=575)
    
    
    root1.mainloop()
    root2.mainloop()
    view.mainloop()



#Initial Running Sequence
createhomepage()
